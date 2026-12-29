"""Playing songs through the API, with a pretend script in place of the real one."""

from __future__ import annotations

import asyncio
import signal
from pathlib import Path

import httpx
import pytest

from lightcontrol import songs
from lightcontrol.api import create_app

from .fake import ADDRESS
from .test_beat import beat


class FakeScript:
    """Says what it is told to, and exits when told to or when signalled."""

    def __init__(self, pid: int) -> None:
        self.pid = pid
        self.stdout = asyncio.StreamReader()
        self.signals: list[int] = []
        self._code: asyncio.Future[int] = asyncio.get_running_loop().create_future()

    async def say(self, line: str) -> None:
        self.stdout.feed_data(line.encode() + b"\n")
        await asyncio.sleep(0.01)

    async def exit(self, code: int) -> None:
        if not self._code.done():
            self.stdout.feed_eof()
            self._code.set_result(code)
        await asyncio.sleep(0.01)

    async def wait(self) -> int:
        return await self._code


@pytest.fixture
def scripts(monkeypatch) -> list[FakeScript]:
    started: list[FakeScript] = []

    async def start(*command: str, **_options: object) -> FakeScript:
        script = FakeScript(len(started))
        script.command = command  # type: ignore[attr-defined]
        started.append(script)
        return script

    def kill(pid: int, number: int) -> None:
        started[pid].signals.append(number)
        if number == signal.SIGKILL or not getattr(started[pid], "stubborn", False):
            started[pid].stdout.feed_eof()
            started[pid]._code.set_result(0)

    monkeypatch.setattr(songs.asyncio, "create_subprocess_exec", start)
    monkeypatch.setattr(songs.os, "killpg", kill)
    monkeypatch.setattr(songs.shutil, "which", lambda _name: "/bin/uv")
    return started


@pytest.fixture
async def api(tmp_path: Path):
    for name in ("b.mp3", "A.WAV", "notes.txt", ".hidden.mp3"):
        (tmp_path / name).touch()
    app = create_app(scan_timeout=0.01, songs=tmp_path)
    async with (
        app.router.lifespan_context(app),
        httpx.AsyncClient(transport=httpx.ASGITransport(app), base_url="http://test:8000") as client,
    ):
        yield client


START = {"song": "b.mp3", "light": "H617A"}


async def test_a_song_from_start_to_finish(api, scripts, tmp_path) -> None:
    idle = (await api.get("/beat")).json()
    assert (idle["songs"], idle["phase"], idle["problem"]) == (["A.WAV", "b.mp3"], "idle", None)

    reply = await api.post("/beat", json={**START, "color": "#A064FF", "bright": 80, "delay": -40})
    assert (reply.json()["phase"], reply.json()["song"], reply.json()["light"]) == ("starting", "b.mp3", ADDRESS)
    command = scripts[0].command
    script = command.index("--script") + 1
    assert Path(command[script]).name == "beat.py"
    args = beat.arguments(command[script + 1 :])  # the real script must accept what it is given
    assert (args.song, args.light, args.color) == ((tmp_path / "b.mp3").resolve(), ADDRESS, "#a064ff")
    assert (args.bright, args.dim, args.delay, args.no_flash_limit) == (80, 10, -40, False)
    assert args.url == "http://test:8000"

    await scripts[0].say("Finding the beat...")
    assert (await api.get("/beat")).json()["phase"] == "starting"
    await scripts[0].say("Playing b.mp3. Ctrl+C stops.")
    assert (await api.get("/beat")).json()["phase"] == "playing"
    await scripts[0].exit(0)
    done = (await api.get("/beat")).json()
    assert (done["phase"], done["song"], done["error"]) == ("idle", None, None)


async def test_the_flash_limit_is_on_unless_turned_off(api, scripts) -> None:
    await api.post("/beat", json={**START, "flash_limit": False})
    assert "--no-flash-limit" in scripts[0].command


async def test_stopping_and_replacing_a_song(api, scripts) -> None:
    assert (await api.post("/beat/stop")).json()["phase"] == "idle"  # nothing to stop
    await api.post("/beat", json=START)
    assert (await api.post("/beat", json={**START, "song": "A.WAV"})).json()["song"] == "A.WAV"
    assert scripts[0].signals == [signal.SIGTERM] and scripts[1].signals == []
    stopped = (await api.post("/beat/stop")).json()
    assert (stopped["phase"], stopped["error"]) == ("idle", None)
    assert scripts[1].signals == [signal.SIGTERM]


async def test_a_script_that_will_not_stop_is_killed(api, scripts, monkeypatch) -> None:
    monkeypatch.setattr(songs, "_STOP_TIMEOUT", 0.01)
    await api.post("/beat", json=START)
    scripts[0].stubborn = True
    assert (await api.post("/beat/stop")).json()["phase"] == "idle"
    assert scripts[0].signals == [signal.SIGTERM, signal.SIGKILL]


async def test_failures_are_explained(api, scripts) -> None:
    await api.post("/beat", json=START)
    await scripts[0].say("beat: could not find a beat in b.mp3")
    await scripts[0].exit(1)
    assert (await api.get("/beat")).json()["error"] == "could not find a beat in b.mp3"
    await api.post("/beat", json=START)
    assert (await api.get("/beat")).json()["error"] is None
    await scripts[1].say("Something: broke")
    await scripts[1].exit(2)
    assert "Something: broke" in (await api.get("/beat")).json()["error"]


@pytest.mark.parametrize(
    ("change", "status"),
    [
        ({"song": "../b.mp3"}, 422),
        ({"song": "notes.txt"}, 422),
        ({"dim": 100}, 422),
        ({"bright": 0}, 422),
        ({"color": "orangish"}, 422),
        ({"light": "H6199"}, 404),
    ],
)
async def test_mistakes_start_nothing(api, scripts, change: dict, status: int) -> None:
    assert (await api.post("/beat", json={**START, **change})).status_code == status
    assert scripts == []


async def test_without_uv_it_says_what_is_missing(api, scripts, monkeypatch) -> None:
    monkeypatch.setattr(songs.shutil, "which", lambda _name: None)
    assert "uv" in (await api.get("/beat")).json()["problem"]
    assert (await api.post("/beat", json=START)).status_code == 422 and scripts == []


async def test_a_32_bit_system_is_told_songs_will_not_play(api, scripts, monkeypatch) -> None:
    monkeypatch.setattr(songs.sys, "maxsize", 2**31 - 1)
    assert "64-bit" in (await api.get("/beat")).json()["problem"]
    assert (await api.post("/beat", json=START)).status_code == 422 and scripts == []


def test_the_script_puts_the_light_back_when_it_is_stopped(tmp_path, monkeypatch) -> None:
    """The server stops it with SIGTERM, possibly twice."""
    sent = []

    class FakeApi:
        def __init__(self, _url: str) -> None: ...

        def request(self, method, path, body=None):
            if method == "GET":
                return {"state": {"brightness": 50, "on": True}}
            signal.raise_signal(signal.SIGTERM)
            sent.append(body)

    def load(_path):
        signal.raise_signal(signal.SIGTERM)
        raise AssertionError("not stopped")

    (tmp_path / "song.mp3").touch()
    monkeypatch.setattr(beat, "Api", FakeApi)
    monkeypatch.setattr(beat, "check_sound", lambda: None)
    monkeypatch.setattr(beat, "load", load)
    monkeypatch.setattr(beat.sys, "argv", ["beat", str(tmp_path / "song.mp3"), "--light", "H617E"])
    before = signal.getsignal(signal.SIGTERM)
    try:
        assert beat.main() == 0
    finally:
        signal.signal(signal.SIGTERM, before)
    assert sent == [{"brightness": 50}]
