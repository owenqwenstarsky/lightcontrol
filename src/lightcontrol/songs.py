"""Play songs on this computer, with or without a light pulsing to them, by running the beat script beside the
server."""

from __future__ import annotations

import asyncio
import os
import shutil
import signal
import sys
from contextlib import suppress
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from .errors import InvalidRequestError

SUFFIXES = frozenset({".mp3", ".wav", ".flac", ".ogg"})
_STOP_TIMEOUT = 15.0  # the script puts the light back before it exits

_HERE = Path(__file__).parent
# Installed packages carry a copy of the script; in the source tree it stays where people run it from.
_SCRIPT = next((p for p in (_HERE / "_beat.py", _HERE.parents[1] / "scripts" / "beat.py") if p.is_file()), None)


@dataclass(frozen=True)
class Playing:
    phase: Literal["idle", "starting", "playing", "stopping"] = "idle"
    song: str | None = None
    light: str | None = None  # the address of the one pulsing, if any
    error: str | None = None  # why the last song failed, if it did


class SongPlayer:
    """Plays one song at a time."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder
        self.now = Playing()
        self.volume = 100  # in percent, for this song and the next ones
        self._process: asyncio.subprocess.Process | None = None
        self._following: asyncio.Task[None] | None = None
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

    async def play(self, song: str, light: str | None, url: str, options: list[str]) -> None:
        """Start a song, in place of any other. Without a light it only plays. `url` is where the script can reach this
        API."""
        if self.problem is not None:
            raise InvalidRequestError(self.problem)
        if song not in await asyncio.to_thread(self.songs):  # which also keeps the path inside the folder
            raise InvalidRequestError(f"there is no song called {song!r}")
        async with self._changing:
            await self._halt()
            path = str((self.folder / song).resolve())
            target = ["--no-light"] if light is None else ["--light", light, "--url", url]
            options = [*target, *options, "--volume", str(self.volume), "--volume-from-stdin"]
            process = await asyncio.create_subprocess_exec(
                *("uv", "run", "--quiet", "--script", str(_SCRIPT), path, *options),
                stdin=asyncio.subprocess.PIPE,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.STDOUT,
                env={**os.environ, "PYTHONUNBUFFERED": "1"},
                start_new_session=True,  # so that uv and the script can be signalled together
            )
            self._process = process
            self.now = Playing("starting", song, light)
            self._following = asyncio.create_task(self._follow(process))
            self.set_volume(self.volume)  # it may have changed while the script was being started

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
        process, following = self._process, self._following
        if process is None or following is None or following.done():
            return
        self.now = Playing("stopping", self.now.song, self.now.light)
        _signal(process, signal.SIGTERM)
        try:
            await asyncio.wait_for(asyncio.shield(following), _STOP_TIMEOUT)
        except TimeoutError:
            _signal(process, signal.SIGKILL)
            await following

    async def _follow(self, process: asyncio.subprocess.Process) -> None:
        """Keep `now` in step with what the script says, until it exits."""
        assert process.stdout is not None
        problem, last = None, ""
        async for raw in process.stdout:
            if not (line := raw.decode(errors="replace").strip()):
                continue
            last = line
            if line.startswith("beat: "):
                problem = line.removeprefix("beat: ")
            elif line.startswith("Playing ") and self.now.phase == "starting":
                self.now = Playing("playing", self.now.song, self.now.light)
        code = await process.wait()
        if problem is None and code != 0 and self.now.phase != "stopping":
            problem = f"the beat script failed: {last or f'exit code {code}'}"
        self.now = Playing(error=problem)


def _signal(process: asyncio.subprocess.Process, number: signal.Signals) -> None:
    with suppress(ProcessLookupError):  # it has just exited
        os.killpg(process.pid, number)
