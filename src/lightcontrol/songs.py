"""Play songs on this computer, alone, with a light pulsing to them or with lights performing a timed show, by running
the beat script beside the server."""

from __future__ import annotations

import asyncio
import json
import os
import shutil
import signal
import sys
from contextlib import suppress
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Literal

from .errors import InvalidRequestError, LightError
from .performer import Performance

SUFFIXES = frozenset({".mp3", ".wav", ".flac", ".ogg"})
_STOP_TIMEOUT = 15.0  # the script puts the light back before it exits

_HERE = Path(__file__).parent
# Installed packages carry a copy of the script; in the source tree it stays where people run it from.
_SCRIPT = next((p for p in (_HERE / "_beat.py", _HERE.parents[1] / "scripts" / "beat.py") if p.is_file()), None)


@dataclass(frozen=True)
class Playing:
    phase: Literal["idle", "starting", "playing", "stopping"] = "idle"
    song: str | None = None
    light: str | None = None  # the address of the one pulsing, if any; a timed show has its own
    timed: bool = False
    error: str | None = None  # why the last song failed, if it did


class SongPlayer:
    """Plays one song at a time."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder
        self.now = Playing()
        self.volume = 100  # in percent, for this song and the next ones
        self._process: asyncio.subprocess.Process | None = None
        self._following: asyncio.Task[None] | None = None
        self._performance: Performance | None = None  # the timed show that is playing
        self._analyses: dict[tuple[str, int, int], asyncio.Task[dict[str, Any]]] = {}  # by path, time and size
        self._changing = asyncio.Lock()

    @property
    def problem(self) -> str | None:
        """Why songs cannot be played here, if they cannot."""
        if _SCRIPT is None:
            return "the beat script is missing"
        if sys.maxsize < 2**32:  # what finds the beat is not made for these, such as 32-bit Raspberry Pi OS
            return "playing songs needs a 64-bit system"
        if shutil.which("uv") is None:
            return "playing songs needs uv: https://docs.astral.sh/uv/"
        return None

    def songs(self) -> list[str]:
        """The path of each song from the folder, with forward slashes, such as "Party/song.mp3"."""
        found: list[Path] = []
        for folder, folders, files in self.folder.walk():  # which does not follow links to folders, as they may loop
            folders[:] = [each for each in folders if not each.startswith(".")]
            songs = (folder / each for each in files if not each.startswith("."))
            found += (
                each.relative_to(self.folder) for each in songs if each.suffix.lower() in SUFFIXES and each.is_file()
            )
        return [each.as_posix() for each in sorted(found, key=lambda each: [part.casefold() for part in each.parts])]

    async def check(self, song: str) -> Path:
        """Where a song is. This also keeps what is asked for inside the folder."""
        if song not in await asyncio.to_thread(self.songs):
            raise InvalidRequestError(f"there is no song called {song!r}")
        return (self.folder / song).resolve()

    @property
    def problems(self) -> list[str]:
        """What is wrong with the lights of the timed show that is playing."""
        return self._performance.problems if self._performance is not None else []

    @property
    def performing(self) -> frozenset[str]:
        """The addresses of the lights that a timed show is using."""
        return self._performance.lights if self._performance is not None else frozenset()

    async def analyse(self, song: str) -> dict[str, Any]:
        """A song's `duration` and `beats`, in seconds, and its `peaks`. It takes a while, so it is done once."""
        if self.problem is not None:
            raise InvalidRequestError(self.problem)
        path = await self.check(song)
        about = path.stat()
        key = str(path), about.st_mtime_ns, about.st_size
        if (task := self._analyses.get(key)) is None or (task.done() and (task.cancelled() or task.exception())):
            task = self._analyses[key] = asyncio.create_task(self._analyse(path))
        return await asyncio.shield(task)  # someone else may be waiting for it too

    async def _analyse(self, path: Path) -> dict[str, Any]:
        process = await self._run(path, ["--analyse"], stderr=asyncio.subprocess.PIPE)
        said, complaint = await process.communicate()
        if process.returncode:
            lines = complaint.decode(errors="replace").strip().splitlines() or [f"exit code {process.returncode}"]
            raise InvalidRequestError(f"cannot analyse this song: {lines[-1].removeprefix('beat: ')}")
        return json.loads(said)

    async def _run(self, path: Path, options: list[str], *, stderr: int) -> asyncio.subprocess.Process:
        return await asyncio.create_subprocess_exec(
            *("uv", "run", "--quiet", "--script", str(_SCRIPT), str(path), *options),
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=stderr,
            env={**os.environ, "PYTHONUNBUFFERED": "1"},
            start_new_session=True,  # so that uv and the script can be signalled together
        )

    async def play(self, song: str, light: str | None, url: str, options: list[str]) -> None:
        """Start a song, in place of any other. Without a light it only plays. `url` is where the script can reach this
        API."""
        if self.problem is not None:
            raise InvalidRequestError(self.problem)
        path = await self.check(song)
        async with self._changing:
            await self._halt()
            target = ["--no-light"] if light is None else ["--light", light, "--url", url]
            await self._start(path, [*target, *options])
            self.now = Playing("starting", song, light)
            self._following = asyncio.create_task(self._follow())
            self.set_volume(self.volume)  # it may have changed while the script was being started

    async def perform(self, song: str, performance: Performance) -> None:
        """Start a song and its timed show, in place of any other song."""
        if self.problem is not None:
            raise InvalidRequestError(self.problem)
        path = await self.check(song)
        async with self._changing:
            await self._halt()
            self.now = Playing("starting", song, timed=True)
            self._performance = performance
            self._following = asyncio.create_task(self._perform(path, performance))

    async def _start(self, path: Path, options: list[str]) -> None:
        options = [*options, "--volume", str(self.volume), "--volume-from-stdin"]
        self._process = await self._run(path, options, stderr=asyncio.subprocess.STDOUT)

    def set_volume(self, volume: int) -> None:
        """Change how loud songs are, including the one playing."""
        self.volume = volume
        if self._process is not None and self.now.phase in ("starting", "playing"):
            assert self._process.stdin is not None
            self._process.stdin.write(b"%d\n" % volume)  # which does nothing if the script has just exited

    async def stop(self) -> None:
        async with self._changing:
            await self._halt()

    async def _halt(self) -> None:
        following = self._following
        if following is None or following.done():
            return
        self.now = replace(self.now, phase="stopping")
        if self._process is not None:
            _signal(self._process, signal.SIGTERM)
        done, _ = await asyncio.wait((following,), timeout=_STOP_TIMEOUT)
        if not done:
            if self._process is not None:
                _signal(self._process, signal.SIGKILL)
            await following

    async def _follow(self) -> None:
        """Keep `now` in step with what the script says, until it exits."""
        problem = await self._listen()
        self.now = Playing(error=problem)

    async def _perform(self, path: Path, performance: Performance) -> None:
        """Get the lights ready, play the song while they follow it, and put them back."""
        problem = None
        try:
            await performance.start()
            if not performance.lights:
                problem = "; ".join(performance.problems)
            elif self.now.phase != "stopping":
                await self._start(path, ["--clock"])
                if self.now.phase == "stopping":  # since then
                    assert self._process is not None
                    _signal(self._process, signal.SIGTERM)
                self.set_volume(self.volume)
                problem = await self._listen(performance)
        except LightError as err:
            problem = str(err)
        finally:
            self.now = replace(self.now, phase="stopping")
            try:
                await performance.stop()
            finally:
                self._performance = None
                self.now = Playing(error=problem)

    async def _listen(self, performance: Performance | None = None) -> str | None:
        """Follow what the script says until it exits. Returns what went wrong, if something did."""
        process = self._process
        assert process is not None and process.stdout is not None
        problem, last = None, ""
        async for raw in process.stdout:
            if not (line := raw.decode(errors="replace").strip()):
                continue
            if performance is not None and line.startswith("At "):
                performance.set_clock(float(line.removeprefix("At ")) * 1000, playing=True)
                continue
            last = line
            if line.startswith("beat: "):
                problem = line.removeprefix("beat: ")
            elif line.startswith("Playing ") and self.now.phase == "starting":
                self.now = replace(self.now, phase="playing")
        code = await process.wait()
        self._process = None
        if problem is None and code != 0 and self.now.phase != "stopping":
            problem = f"the beat script failed: {last or f'exit code {code}'}"
        return problem


def _signal(process: asyncio.subprocess.Process, number: signal.Signals) -> None:
    with suppress(ProcessLookupError):  # it has just exited
        os.killpg(process.pid, number)
