"""Finding the beat in made-up songs, and the beat script's decisions on a pretend clock: no sound, light or network."""

from __future__ import annotations

import contextlib
import importlib.util
import json
import sys
from itertools import pairwise
from pathlib import Path
from types import SimpleNamespace

import httpx
import numpy as np
import pytest

from lightcontrol.api import create_app

_SPEC = importlib.util.spec_from_file_location("beat", Path(__file__).parents[1] / "scripts" / "beat.py")
assert _SPEC is not None and _SPEC.loader is not None
beat = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(beat)


def every(gap: float, end: float, start: float = 0.5) -> list[float]:
    return [start + n * gap for n in range(int((end - start) / gap))]


class Show:
    """Plays a song on a pretend clock and records when the light shows each brightness."""

    def __init__(self, trips=(0.115,), fail=()) -> None:
        self.time, self.seen, self.calls = 0.0, [], 0
        self._trips, self._fail = trips, fail

    def send(self, level: int) -> None:
        trip = self._trips[self.calls % len(self._trips)]
        self.calls += 1
        if self.calls in self._fail:
            self.time += 0.05
            raise beat.Problem("lost")
        self.seen.append((self.time + trip / 2, level))
        self.time += trip

    def sleep(self, seconds: float) -> None:
        self.time += seconds

    def run(self, beats, end: float, delay: float = 0.0, min_gap: float = beat.SAFE_GAP) -> list[float]:
        """The moments of full brightness."""
        beat.pulse(
            beats,
            bright=100,
            dim=10,
            delay=delay,
            min_gap=min_gap,
            position=lambda: self.time,
            playing=lambda: self.time < end,
            send=self.send,
            sleep=self.sleep,
        )
        return [when for when, level in self.seen if level == 100]


def drums(hits, end: float, rate: int, channels: int = 1) -> np.ndarray:
    """A song that is only a drum, over a little noise."""
    song = np.random.default_rng(0).normal(0, 0.01, int(end * rate))
    when = np.arange(int(0.08 * rate)) / rate
    drum = np.exp(-when / 0.015) * np.sin(2 * np.pi * 180 * when)
    for hit in hits:
        at = int(hit * rate)
        song[at : at + len(drum)] += drum[: len(song) - at]
    return np.repeat(song[:, None], channels, axis=1).astype(np.float32)


@pytest.mark.parametrize(
    ("bpm", "rate", "channels"), [(75, 44100, 2), (90, 48000, 2), (120, 22050, 1), (133, 44100, 1), (150, 48000, 2)]
)
def test_beats_are_found_where_the_drum_is(bpm: int, rate: int, channels: int) -> None:
    hits = every(60 / bpm, 30)
    beats = beat.find_beats(drums(hits, 30, rate, channels), rate)
    # It takes a beat or two to settle in, and may leave off the last.
    beats, hits = ([each for each in times if 1.7 < each < 27.9] for times in (beats, hits))
    assert len(beats) == len(hits)
    assert max(abs(a - b) for a, b in zip(beats, hits, strict=True)) < 0.03


def test_beats_keep_going_through_a_break_but_not_past_the_end() -> None:
    hits = every(0.5, 30)
    played = [hit for hit in hits if not 10 <= hit < 14]
    beats = beat.find_beats(drums(played, 40, 44100), 44100)
    assert all(b - a == pytest.approx(0.5, abs=0.06) for a, b in pairwise(beats))
    assert beats[0] < 1.1 and played[-1] - 0.6 < beats[-1] < played[-1] + 0.6


def test_silence_and_very_short_songs_do_not_fail() -> None:
    assert beat.find_beats(np.zeros((44100, 2), np.float32), 44100) == []
    song = drums(every(0.5, 3, start=0.01), 3, 44100)
    for length in (1, 600, 2000, 5000, 20000, 60000):
        assert all(0 <= each <= length / 44100 for each in beat.find_beats(song[:length], 44100))


@pytest.mark.parametrize("bpm", [60, 90, 120, 150])
def test_every_beat_flashes_on_time_and_dims_before_the_next(bpm: int) -> None:
    beats = beat.thin(every(60 / bpm, 30))
    show = Show(trips=(0.105, 0.115, 0.144, 0.11))
    flashes = show.run(beats, 30)
    assert len(flashes) == len(beats)
    assert max(abs(a - b) for a, b in zip(flashes, beats, strict=True)) < 0.03
    for start, stop in pairwise(flashes):
        levels = [level for when, level in show.seen if start <= when < stop]
        assert levels == sorted(levels, reverse=True) and levels[-1] == 10


@pytest.mark.parametrize(("bpm", "step"), [(120, 1), (160, 1), (178, 2), (200, 2), (320, 2), (400, 3)])
def test_fast_songs_skip_beats_evenly(bpm: int, step: int) -> None:
    wobbly = [when + (0.01 if n % 2 else 0) for n, when in enumerate(every(60 / bpm, 20))]
    kept = beat.thin(wobbly)
    assert kept == wobbly[::step]
    assert all(b - a >= beat.SAFE_GAP for a, b in pairwise(kept))


def test_thin_handles_few_and_crowded_beats() -> None:
    assert beat.thin([]) == [] and beat.thin([1.0]) == [1.0]
    assert beat.thin([0, 0.5, 1.0, 1.1, 1.5, 2.0]) == [0, 0.5, 1.0, 1.5, 2.0]


def test_never_more_than_three_flashes_a_second_even_when_the_light_lags() -> None:
    show = Show(trips=(0.1, 0.1, 0.35, 0.1, 0.2, 0.05))
    flashes = show.run(beat.thin(every(0.37, 60)), 60)
    assert len(flashes) > 100
    # Four flashes within a second would mean three gaps in less than one.
    assert all(d - a >= 0.95 for a, d in zip(flashes, flashes[3:], strict=False))


@pytest.mark.parametrize("bpm", [180, 200, 220])
def test_without_the_limit_fast_songs_flash_on_every_beat(bpm: int) -> None:
    beats = every(60 / bpm, 30)
    assert beat.thin(beats, beat.FASTEST_GAP) == beats
    show = Show(trips=(0.105, 0.115, 0.144, 0.11))
    flashes = show.run(beats, 30, min_gap=beat.FASTEST_GAP)
    assert len(flashes) == len(beats)
    assert max(abs(a - b) for a, b in zip(flashes, beats, strict=True)) < 0.05
    for start, stop in pairwise(flashes):
        assert min(level for when, level in show.seen if start <= when < stop) == 10


@pytest.mark.parametrize("flags", [[], ["--no-flash-limit"]])
def test_turning_the_limit_off_warns_and_goes_on(flags, tmp_path, monkeypatch, capsys) -> None:
    used = {}

    class FakeApi:
        def __init__(self, _url: str) -> None: ...

        def request(self, _method, _path, _body=None):
            return {"state": {"brightness": 50, "on": True}}

    class FakePlayer(contextlib.nullcontext):
        position = playing = None

        def __init__(self, *_: object) -> None:
            super().__init__()

    (tmp_path / "song.mp3").touch()
    monkeypatch.setattr(beat, "Api", FakeApi)
    monkeypatch.setattr(beat, "Player", FakePlayer)
    monkeypatch.setattr(beat, "check_sound", lambda: None)
    monkeypatch.setattr(beat, "load", lambda _path: (None, 44100))
    monkeypatch.setattr(beat, "find_beats", lambda *_: every(0.3, 10))
    monkeypatch.setattr(beat, "pulse", lambda beats, **options: used.update(options, beats=beats))
    beat.run(beat.arguments([str(tmp_path / "song.mp3"), "--light", "H617E", *flags]))
    assert ("WARNING" in capsys.readouterr().err) is bool(flags)
    assert used["min_gap"] == (beat.FASTEST_GAP if flags else beat.SAFE_GAP)
    assert used["beats"] == every(0.3, 10)[:: 1 if flags else 2]


def test_without_a_light_the_song_plays_to_its_end_and_nothing_else_happens(tmp_path, monkeypatch, capsys) -> None:
    def untouched(*_: object) -> None:
        raise AssertionError("only a light needs this")

    class FakePlayer:
        def __init__(self, samples: object, rate: int, volume: int) -> None:
            assert (samples, rate, volume) == ("samples", 44100, 40)
            self.left, self.events = 3, events

        def __enter__(self) -> None:
            self.events.append("start")

        def __exit__(self, *_: object) -> None:
            self.events.append("close")

        def playing(self) -> bool:
            self.left -= 1
            return self.left >= 0

    events: list[str] = []
    (tmp_path / "song.mp3").touch()
    monkeypatch.setattr(beat, "Api", untouched)
    monkeypatch.setattr(beat, "find_beats", untouched)
    monkeypatch.setattr(beat, "check_sound", lambda: None)
    monkeypatch.setattr(beat, "load", lambda _path: ("samples", 44100))
    monkeypatch.setattr(beat, "Player", FakePlayer)
    monkeypatch.setattr(beat.time, "sleep", lambda _seconds: events.append("wait"))
    beat.run(beat.arguments([str(tmp_path / "song.mp3"), "--no-light", "--volume", "40"]))
    assert events == ["start", "wait", "wait", "wait", "close"]
    assert capsys.readouterr().out.startswith("Playing song.mp3")  # which the server waits for


def test_missing_portaudio_is_explained_before_anything_else(tmp_path, monkeypatch, capsys) -> None:
    class NoPortAudio:
        def find_spec(self, name, *_: object) -> None:
            if name == "sounddevice":
                raise OSError("PortAudio library not found")

    def untouched(*_: object) -> None:
        raise AssertionError("went on without sound")

    (tmp_path / "song.mp3").touch()
    monkeypatch.delitem(sys.modules, "sounddevice", raising=False)
    monkeypatch.setattr(sys, "meta_path", [NoPortAudio(), *sys.meta_path])
    monkeypatch.setattr(beat, "Api", untouched)
    monkeypatch.setattr(sys, "argv", ["beat", str(tmp_path / "song.mp3"), "--light", "H617E"])
    monkeypatch.setattr(beat.signal, "signal", lambda *_: None)
    assert beat.main() == 1
    assert "apt install libportaudio2" in capsys.readouterr().err


def test_a_long_stall_skips_beats_instead_of_catching_up() -> None:
    beats = every(0.5, 20)
    show = Show(trips=(*[0.115] * 20, 2.0, *[0.115] * 500))
    flashes = show.run(beats, 20)
    assert all(min(abs(when - each) for each in beats) <= 0.13 for when in flashes[8:])
    assert len(beats) - 6 <= len(flashes) < len(beats)


def test_quiet_stretches_keep_the_connection_open() -> None:
    show = Show()
    show.run([1.0, 20.0], 30)
    assert max(b - a for (a, _), (b, _) in pairwise(show.seen)) < 2.5
    assert len(show.seen) < 60


def test_delay_moves_the_light() -> None:
    beats = every(0.5, 10)
    for delay in (0.2, -0.05):
        flashes = Show().run(beats, 10, delay=delay)
        assert flashes[5] - beats[5] == pytest.approx(delay, abs=0.02)


def test_a_failed_command_is_reported_once_and_the_song_goes_on(capsys) -> None:
    flashes = Show(fail=(5, 30)).run(every(0.5, 20), 20)
    assert len(flashes) > 30
    assert capsys.readouterr().err.count("missed a command") == 1


@pytest.mark.parametrize(
    "setup",
    [
        [("", {"color": "#a064ff", "brightness": 50})],
        [("", {"kelvin": 4000, "brightness": 30})],
        [("", {"scene": "Sunrise", "brightness": 80})],
        [("", {"music": "energetic"})],
        [("/pattern", {"name": "Nebula", "speed": 12}), ("", {"brightness": 40})],
        [("/pattern", {"name": "Embers"})],
        [("/paint", {"colors": ["red", "blue"], "motion": "twinkle"})],
        [("", {"color": "red"}), ("/segments", {"segments": [2, 5], "color": "blue"})],
        [("", {"kelvin": 3000}), ("/segments", {"segments": [2, 5], "color": "blue"})],
        [("", {"color": "red", "brightness": 20}), ("/off", None)],
    ],
)
async def test_the_light_goes_back_to_how_it_was(setup) -> None:
    app = create_app(scan_timeout=0.01)
    async with (
        app.router.lifespan_context(app),
        httpx.AsyncClient(transport=httpx.ASGITransport(app), base_url="http://test") as api,
    ):

        async def post(path, body) -> None:
            reply = await api.post("/lights/H617A" + path, json=body)
            assert reply.status_code == 200, reply.text

        for path, body in setup:
            await post(path, body)
        before = (await api.get("/lights/H617A")).json()["state"]
        await post("", {"color": "#ff5f28"})
        await post("", {"brightness": 100})
        for path, body in beat.undo(before, recolored=True):
            await post(path, body)
        assert (await api.get("/lights/H617A")).json()["state"] == before


def test_volume_goes_from_silence_to_the_song_as_it_is() -> None:
    gains = [beat.gain(volume) for volume in range(101)]
    assert (gains[0], gains[100]) == (0, 1)
    assert gains == sorted(set(gains))


def test_the_volume_follows_each_line() -> None:
    player = SimpleNamespace(volume=100)
    heard = []

    def lines():
        for line in (b"40\n", b"0\n", b"75\n"):
            yield line
            heard.append(player.volume)

    beat.follow_volume(player, lines())
    assert heard == [40, 0, 75]


def test_the_player_slides_to_a_new_volume(monkeypatch) -> None:
    np = pytest.importorskip("numpy", reason="needs numpy, which only the script uses")

    class Stop(Exception): ...

    fake = SimpleNamespace(CallbackStop=Stop, PortAudioError=OSError, OutputStream=lambda **_: None)
    monkeypatch.setitem(sys.modules, "sounddevice", fake)
    samples = np.linspace(-1, 1, 1000, dtype="float32").reshape(500, 2)
    player = beat.Player(samples, 100)
    times = SimpleNamespace(outputBufferDacTime=0.0)

    def fill():
        out = np.full((200, 2), 9, dtype="float32")
        with contextlib.suppress(Stop):
            player._fill(out, 200, times, None)
        return out

    assert (fill() == samples[:200]).all()  # untouched at full volume
    player.volume = 50
    ratio = fill() / samples[200:400]
    assert ratio[0] == pytest.approx(1) and ratio[-1] == pytest.approx(0.25)
    assert (np.diff(ratio[:, 0]) < 0).all() and np.abs(np.diff(ratio[:, 0])).max() < 0.01
    out = fill()  # the end of the song, and silence after it
    assert out[:100] == pytest.approx(samples[400:] * 0.25) and (out[100:] == 0).all()


def test_arguments(capsys) -> None:
    args = beat.arguments(["song.mp3", "#a064ff", "--light", "H617E", "--delay", "-40"])
    assert (args.color, args.bright, args.dim, args.delay) == ("#a064ff", 100, 10, -40)
    assert (args.volume, args.volume_from_stdin) == (100, False)
    assert beat.arguments(["song.mp3", "--volume", "0"]).volume == 0
    for bad in (
        ["--volume", "101"],
        ["--volume", "-1"],
        ["--bright", "0"],
        ["--dim", "101"],
        ["--bright", "20", "--dim", "20"],
        ["--dim", "x"],
        ["--no-light", "--light", "H617E"],
        ["#a064ff", "--no-light"],
    ):
        with pytest.raises(SystemExit):
            beat.arguments(["song.mp3", *bad])


# Alone, for timed shows


def test_an_analysis_has_what_an_editor_draws() -> None:
    samples = np.zeros((2205, 2), dtype="float32")  # a tenth of a second
    samples[441:661, 1] = -0.5
    samples[1764:, 0] = 0.25
    found = beat.analyse(samples, 22050)
    assert found["duration"] == 0.1 and all(0 <= each <= 0.1 for each in found["beats"])
    assert found["peaks"] == [0, 0, 100, 0, 0, 0, 0, 0, 50, 50]
    assert beat.analyse(np.zeros((100, 1), dtype="float32"), 22050)["peaks"] == [0]


def test_analysing_prints_only_json(tmp_path, monkeypatch, capsys) -> None:
    (tmp_path / "song.mp3").touch()
    monkeypatch.setattr(beat, "load", lambda _path: (np.zeros((100, 1), dtype="float32"), 100))
    beat.run(beat.arguments([str(tmp_path / "song.mp3"), "--analyse"]))
    assert json.loads(capsys.readouterr().out) == {"duration": 1.0, "beats": [], "peaks": [0] * 100}


def test_a_song_alone_says_where_it_is_and_needs_no_light(tmp_path, monkeypatch, capsys) -> None:
    (tmp_path / "song.mp3").touch()
    now = [0.0]

    class FakePlayer:
        volume = 100
        started = staticmethod(lambda: now[0] > 0.02)  # sound cards take a moment
        playing = staticmethod(lambda: now[0] < 0.6)
        position = staticmethod(lambda: now[0] - 0.1)
        __enter__ = __exit__ = lambda self, *_: self

    def sleep(seconds: float) -> None:
        now[0] += seconds

    monkeypatch.setattr(beat, "check_sound", lambda: None)
    monkeypatch.setattr(beat, "load", lambda _path: (None, 100))
    monkeypatch.setattr(beat, "Player", lambda *_: FakePlayer())
    tell = beat.tell_time
    monkeypatch.setattr(beat, "tell_time", lambda player: tell(player, sleep))
    beat.run(beat.arguments([str(tmp_path / "song.mp3"), "--clock"]))
    first, *told = capsys.readouterr().out.splitlines()
    assert first.startswith("Playing song.mp3")
    times = [float(line.removeprefix("At ")) for line in told]
    assert times == pytest.approx([-0.07, 0.18, 0.43])


def test_only_one_way_to_be_alone() -> None:
    with pytest.raises(SystemExit):
        beat.arguments(["song.mp3", "--clock", "--analyse"])
