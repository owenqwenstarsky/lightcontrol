"""Playing songs through the API, with a pretend script in place of the real one."""

from __future__ import annotations

import asyncio
import io
import shutil
import signal
import subprocess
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
        self.stdin = io.BytesIO()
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


async def test_a_song_can_play_without_a_light(api, scripts, scanner, tmp_path) -> None:
    reply = (await api.post("/beat", json={"song": "b.mp3"})).json()
    assert (reply["phase"], reply["song"], reply["light"]) == ("starting", "b.mp3", None)
    command = scripts[0].command
    args = beat.arguments(command[command.index("--script") + 2 :])
    assert (args.song, args.no_light, args.light) == ((tmp_path / "b.mp3").resolve(), True, None)
    assert args.volume_from_stdin
    await scripts[0].say("Playing b.mp3. Ctrl+C stops.")
    playing = (await api.get("/beat")).json()
    assert (playing["phase"], playing["light"]) == ("playing", None)
    assert (await api.post("/beat/stop")).json()["phase"] == "idle"
    assert scripts[0].signals == [signal.SIGTERM]
    assert scanner.scans == 0  # nor was one looked for


async def test_songs_with_and_without_a_light_replace_each_other(api, scripts) -> None:
    without = {**START, "light": None}
    for number, (body, light) in enumerate([(START, ADDRESS), (without, None), (START, ADDRESS)]):
        assert (await api.post("/beat", json=body)).json()["light"] == light
        assert [script.signals for script in scripts] == [[signal.SIGTERM]] * number + [[]]


async def test_songs_in_folders_are_listed_and_played(api, scripts, tmp_path) -> None:
    for path in (
        "Party/Late night/d.flac",
        "Party/c.ogg",
        "Party/cover.jpg",
        "a/z.mp3",
        "Empty/notes.txt",
        ".git/no.mp3",
    ):
        (tmp_path / path).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / path).touch()
    (tmp_path / "folder.mp3").mkdir()
    (tmp_path / "Party" / "loop").symlink_to(tmp_path, target_is_directory=True)
    (tmp_path / "Party" / "linked.mp3").symlink_to(tmp_path / "b.mp3")
    assert (await api.get("/beat")).json()["songs"] == [
        *("a/z.mp3", "A.WAV", "b.mp3"),
        *("Party/c.ogg", "Party/Late night/d.flac", "Party/linked.mp3"),
    ]
    reply = await api.post("/beat", json={**START, "song": "Party/Late night/d.flac"})
    assert (reply.status_code, reply.json()["song"]) == (200, "Party/Late night/d.flac")
    assert str((tmp_path / "Party" / "Late night" / "d.flac").resolve()) in scripts[0].command


async def test_without_a_songs_folder_there_are_no_songs(tmp_path) -> None:
    assert songs.SongPlayer(tmp_path / "missing").songs() == []


@pytest.mark.skipif(shutil.which("node") is None, reason="needs Node.js")
def test_the_web_app_sorts_songs_into_folders() -> None:
    ran = subprocess.run(
        ["node", "--test", Path(__file__).with_name("songs.test.js")], capture_output=True, text=True, timeout=60
    )
    assert ran.returncode == 0, ran.stdout + ran.stderr


async def test_the_flash_limit_is_on_unless_turned_off(api, scripts) -> None:
    await api.post("/beat", json={**START, "flash_limit": False})
    assert "--no-flash-limit" in scripts[0].command


async def test_the_volume_changes_while_a_song_plays_and_stays_for_the_next(api, scripts) -> None:
    def started_at(script: FakeScript) -> int:
        args = beat.arguments(script.command[script.command.index("--script") + 2 :])
        assert args.volume_from_stdin
        return args.volume

    async def set_volume(volume: int) -> None:
        assert (await api.post("/beat/volume", json={"volume": volume})).status_code == 204
        assert (await api.get("/beat")).json()["volume"] == volume

    assert (await api.get("/beat")).json()["volume"] == 100
    await set_volume(60)  # with nothing playing
    await api.post("/beat", json=START)
    assert started_at(scripts[0]) == 60
    await set_volume(50)  # while finding the beat
    await scripts[0].say("Playing b.mp3. Ctrl+C stops.")
    await set_volume(0)
    heard = scripts[0].stdin.getvalue()
    assert heard.splitlines() == [b"60", b"50", b"0"]
    await scripts[0].exit(0)
    await set_volume(30)
    assert scripts[0].stdin.getvalue() == heard
    await api.post("/beat", json=START)
    assert started_at(scripts[1]) == 30


async def test_a_volume_set_while_the_script_starts_is_not_lost(scripts, tmp_path, monkeypatch) -> None:
    (tmp_path / "b.mp3").touch()
    player = songs.SongPlayer(tmp_path)
    start = songs.asyncio.create_subprocess_exec

    async def slow_start(*command: str, **options: object) -> FakeScript:
        player.set_volume(20)
        return await start(*command, **options)

    monkeypatch.setattr(songs.asyncio, "create_subprocess_exec", slow_start)
    await player.play("b.mp3", ADDRESS, "http://test", [])
    assert scripts[0].stdin.getvalue() == b"20\n"
    await player.stop()


@pytest.mark.parametrize("body", [{"volume": -1}, {"volume": 101}, {"volume": 1.5}, {"volume": None}, {}])
async def test_impossible_volumes_change_nothing(api, body: dict) -> None:
    assert (await api.post("/beat/volume", json=body)).status_code == 422
    assert (await api.get("/beat")).json()["volume"] == 100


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
        ({"song": "Party/../b.mp3"}, 422),
        ({"song": "notes.txt"}, 422),
        ({"dim": 100}, 422),
        ({"bright": 0}, 422),
        ({"color": "orangish"}, 422),
        ({"light": "H6199"}, 404),
        ({"light": None, "color": "red"}, 422),
        ({"light": None, "flash_limit": False}, 422),
        ({"light": None, "song": "missing.mp3"}, 422),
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
