"""Timed shows on simulated lights: on time, in step with the song, and gone without a trace afterwards."""

from __future__ import annotations

import asyncio
import time
from pathlib import Path

import httpx
import pytest

from lightcontrol import Light, performer
from lightcontrol import light as light_module
from lightcontrol.api import create_app
from lightcontrol.errors import LightNotFoundError
from lightcontrol.performer import Performance
from lightcontrol.show import Show, Track

from .fake import ADDRESS, NAME, FakeClient, FakeScanner, FakeStrip
from .test_beat import beat
from .test_songs import FakeScript, scripts  # noqa: F401 - a fixture

OTHER = "11:22:33:44:55:66"
BLACK, RED, BLUE = "#000000", "#ff0000", "#0000ff"


def shown(strip: FakeStrip) -> list[str]:
    return ["#" + bytes(segment[1:]).hex() for segment in strip.segments]


def track(rows: dict[int, list] | None = None, light: str = ADDRESS, **more) -> dict:
    rows = rows or {}
    about = {"light": light, "name": "Desk", "model": "H617A", "segments": 15}
    return {**about, "rows": [rows.get(n, []) for n in range(15)], **more}


def every(*spans: list, **more) -> dict:
    return track({n: list(spans) for n in range(15)}, **more)


def show(*tracks: dict) -> Show:
    return Show(tracks=[Track.model_validate(each) for each in tracks])


async def until(right, seconds: float = 2.0) -> None:
    async with asyncio.timeout(seconds):
        while not right():
            await asyncio.sleep(0.002)


@pytest.fixture
def strips(strip: FakeStrip, monkeypatch: pytest.MonkeyPatch) -> dict[str, FakeStrip]:
    """Two lights nearby."""
    both = {ADDRESS: strip, OTHER: FakeStrip()}
    FakeScanner.nearby = [(ADDRESS, NAME, -50), (OTHER, "ihoment_H617A_5566", -60)]

    async def connect(found, on_lost) -> FakeClient:
        return FakeClient(both[found.address], on_lost)

    monkeypatch.setattr(light_module, "open_connection", connect)
    return both


@pytest.fixture
async def find():
    lights: dict[str, Light] = {}

    async def find(address: str) -> Light:
        if address not in lights:
            lights[address] = Light(address, scan_timeout=0.01)
        return lights[address]

    yield find
    for light in lights.values():
        await light.close()


async def test_changes_come_on_time(find, strip: FakeStrip) -> None:
    strip.delay = 0.03  # a light that takes 30 ms to hear a command
    performance = Performance(show(every([500, 700, RED, None], [900, 1100, BLUE, None])), find)
    await performance.start()
    performance.set_clock(0, playing=False)
    await until(lambda: set(shown(strip)) == {BLACK})
    performance.set_clock(200, playing=True)
    began = time.monotonic() - 0.2
    for moment, color in ((0.5, RED), (0.7, BLACK), (0.9, BLUE), (1.1, BLACK)):
        await until(lambda color=color: set(shown(strip)) == {color})
        assert abs(time.monotonic() - began - moment) < 0.04, (moment, color)
    strip.delay = 0
    await performance.stop()


async def test_a_change_of_many_colours_begins_early_enough_to_be_half_done_on_time(find, strip: FakeStrip) -> None:
    strip.delay = 0.03
    colors = [f"#{at * 40 + 50:02x}0000" for at in range(5)]
    rows = {n: [[1000, 3000, colors[n // 3], None]] for n in range(15)}
    performance = Performance(show(track(rows)), find)
    await performance.start()
    await until(lambda: set(shown(strip)) == {BLACK})
    performance.set_clock(600, playing=True)
    began = time.monotonic() - 0.6
    await until(lambda: any(each != BLACK for each in shown(strip)))
    first = time.monotonic() - began
    await until(lambda: BLACK not in shown(strip))
    assert first < 1.0 < time.monotonic() - began < 1.15
    strip.delay = 0
    await performance.stop()


async def test_a_light_that_falls_behind_skips_to_where_the_song_is(find, strip: FakeStrip) -> None:
    strip.delay = 0.05
    spans = [[n * 10, n * 10 + 10, f"#{n % 200 + 20:02x}0000", None] for n in range(100)]
    performance = Performance(show(every(*spans, [1000, 5000, BLUE, None])), find, limited=False)
    await performance.start()
    sent = len(strip.commands)
    performance.set_clock(0, playing=True)
    began = time.monotonic()
    await until(lambda: set(shown(strip)) == {BLUE})
    assert time.monotonic() - began < 1.1 and len(strip.commands) - sent < 25
    strip.delay = 0
    await performance.stop()


async def test_moving_around_in_a_paused_song_shows_that_moment(find, strip: FakeStrip) -> None:
    rows = {3: [[1000, 2000, RED, None]]}
    performance = Performance(show(track(rows, brightness=[[1000, 100], [1001, 30]])), find)
    await performance.start()
    for position, color, level in ((1500, RED, 30), (500, BLACK, 100), (1999, RED, 30), (2000, BLACK, 30)):
        performance.set_clock(position, playing=False)
        await until(lambda c=color, n=level: shown(strip)[3] == c and strip.brightness == n)
        assert set(shown(strip)) == {color, BLACK}
    await performance.stop()


async def test_a_delay_moves_one_light(find, strip: FakeStrip) -> None:
    performance = Performance(show(every([1000, 2000, RED, None], delay=300)), find)
    await performance.start()
    performance.set_clock(1200, playing=False)
    await asyncio.sleep(0.05)
    assert set(shown(strip)) == {BLACK}
    performance.set_clock(1300, playing=False)
    await until(lambda: set(shown(strip)) == {RED})
    await performance.stop()


async def test_effects_start_and_the_paint_comes_back_after_them(find, strip: FakeStrip) -> None:
    effects = [
        {"start": 1000, "end": 2000, "kind": "scene", "name": "Sunrise"},
        {"start": 2000, "end": 3000, "kind": "pattern", "name": "Prism", "speed": 70},
        {"start": 3000, "end": 4000, "kind": "white", "kelvin": 3000},
        {"start": 4000, "end": 5000, "kind": "painting", "colors": [RED] * 60, "motion": "twinkle", "speed": 5},
    ]
    performance = Performance(show(every([0, 9000, BLUE, None], effects=effects)), find)
    await performance.start()
    performance.set_clock(500, playing=False)
    await until(lambda: set(shown(strip)) == {BLUE})
    light = await find(ADDRESS)
    for position, right in (
        (1500, lambda: strip.mode is not None and strip.mode[0] == 0x04),
        (2500, lambda: light.state.effect == "Prism" and light.state.painting.speed == 70),
        (3500, lambda: strip.mode is None and light.state.kelvin == 3000),
        (4500, lambda: light.state.mode == "painting" and set(light.state.painting.colors) == {RED}),
        (5500, lambda: strip.mode is None and set(shown(strip)) == {BLUE}),
    ):
        performance.set_clock(position, playing=False)
        await until(right)
    assert performance.problems == []
    await performance.stop()


async def test_an_effect_this_light_lacks_is_reported_and_the_show_goes_on(find, strip: FakeStrip) -> None:
    effects = [{"start": 1000, "end": 2000, "kind": "scene", "name": "Nonsense"}]
    performance = Performance(show(every([2000, 3000, RED, None], effects=effects)), find)
    await performance.start()
    performance.set_clock(1500, playing=False)
    await until(lambda: performance.problems)
    assert "Nonsense" in performance.problems[0] and performance.problems[0].startswith("Desk: ")
    performance.set_clock(2500, playing=False)
    await until(lambda: set(shown(strip)) == {RED})
    assert performance.problems == []
    await performance.stop()


@pytest.mark.parametrize("mode", ["off", "dim", "mixed", "scene", "pattern"])
async def test_whatever_was_on_comes_back(find, strip: FakeStrip, mode: str) -> None:
    light = await find(ADDRESS)
    match mode:
        case "dim":
            await light.set(color="orange", brightness=7)
        case "mixed":
            await light.set_color("orange")
            await light.set_segments([2, 3], color="blue", brightness=20)
        case "scene":
            await light.set(scene="Sunrise", brightness=60)
        case "pattern":
            await light.set_pattern("Prism", speed=77)
    before = await light.refresh()
    effects = [{"start": 1000, "end": 2000, "kind": "pattern", "name": "Lava"}]
    performance = Performance(show(every([0, 900, RED, None], effects=effects, brightness=[[0, 90]])), find)
    await performance.start()
    performance.set_clock(500, playing=False)
    await until(lambda: set(shown(strip)) == {RED} and strip.brightness == 90)
    if mode != "scene":
        performance.set_clock(1500, playing=False)
        await until(lambda: light.state.effect == "Lava")
    await performance.stop()
    assert await light.refresh() == before and strip.on == (mode != "off")


async def test_lights_follow_their_own_tracks(find, strips) -> None:
    performance = Performance(show(every([0, 900, RED, None]), every([0, 900, BLUE, None], light=OTHER)), find)
    await performance.start()
    performance.set_clock(500, playing=False)
    await until(lambda: set(shown(strips[ADDRESS])) == {RED} and set(shown(strips[OTHER])) == {BLUE})
    assert performance.lights == {ADDRESS, OTHER} and performance.status == {ADDRESS: None, OTHER: None}
    await performance.stop()
    assert not strips[ADDRESS].on and not strips[OTHER].on


async def test_a_missing_light_does_not_stop_the_others(strips, find) -> None:
    async def only_one(address: str) -> Light:
        if address == OTHER:
            raise LightNotFoundError("not seen nearby")
        return await find(address)

    performance = Performance(show(every([0, 900, RED, None]), every(light=OTHER, name="TV")), only_one)
    await performance.start()
    assert performance.problems == ["TV: not seen nearby"] and performance.lights == {ADDRESS}
    await until(lambda: set(shown(strips[ADDRESS])) == {RED})
    await performance.stop()


async def test_editing_changes_what_the_lights_show(find, strips) -> None:
    performance = Performance(show(every([0, 900, RED, None])), find)
    await performance.start()
    await until(lambda: set(shown(strips[ADDRESS])) == {RED})
    both = show(every([0, 900, BLUE, None]), every([0, 900, RED, None], light=OTHER))
    await performance.update(both, limited=True)
    await until(lambda: set(shown(strips[ADDRESS])) == {BLUE} and set(shown(strips[OTHER])) == {RED})
    await performance.update(show(every(light=OTHER)), limited=True)
    assert not strips[ADDRESS].on and performance.lights == {OTHER}
    await performance.stop()


async def test_a_lost_light_is_reported_and_comes_back(find, strip: FakeStrip, monkeypatch) -> None:
    monkeypatch.setattr(performer, "_RETRY", 0.01)
    monkeypatch.setattr("lightcontrol.light._LIVE_REPLY", 0.05)
    performance = Performance(show(every([0, 900, RED, None], [900, 2000, BLUE, None])), find)
    await performance.start()
    await until(lambda: set(shown(strip)) == {RED})
    strip.deaf = True
    performance.set_clock(1500, playing=False)
    await until(lambda: performance.problems)
    strip.deaf = False
    await until(lambda: set(shown(strip)) == {BLUE} and not performance.problems, 5)
    await performance.stop()


async def test_a_quiet_stretch_keeps_the_light_connected(find, strip: FakeStrip, monkeypatch) -> None:
    monkeypatch.setattr(performer, "_KEEP_ALIVE", 0.01)
    performance = Performance(show(every()), find)
    await performance.start()
    (await find(ADDRESS))._known.link.idle_release = 0.5
    await asyncio.sleep(0.8)
    assert len(strip.clients) == 1 and strip.clients[0].is_connected
    await performance.stop()


# Over the API


@pytest.fixture
async def api(tmp_path: Path, strips):
    (tmp_path / "Party").mkdir()
    for name in ("b.mp3", "Party/a.flac"):
        (tmp_path / name).write_bytes(b"0123456789")
    app = create_app(scan_timeout=0.01, songs=tmp_path, live_timeout=0.3)
    async with (
        app.router.lifespan_context(app),
        httpx.AsyncClient(transport=httpx.ASGITransport(app), base_url="http://test") as client,
    ):
        yield client


SONG = {"song": "b.mp3"}


async def save(api, *tracks: dict, song: str = "b.mp3", revision: int = 0) -> dict:
    reply = await api.put("/show", params={"song": song}, json={"tracks": list(tracks), "revision": revision})
    assert reply.status_code == 200, reply.text
    return reply.json()


async def test_saving_and_loading_a_show(api, tmp_path: Path) -> None:
    empty = (await api.get("/show", params=SONG)).json()
    assert empty == {
        "show": {"version": 1, "revision": 0, "grid": {"shift": 0, "bar": 0, "bpm": None}, "tracks": []},
        "warnings": [],
    }
    strobe = [[1000 + n * 100, 1050 + n * 100, "#ffffff", None] for n in range(20)]
    saved = await save(api, every(*strobe), song="Party/a.flac")
    assert saved["revision"] == 1
    assert saved["warnings"][0]["flashes"] and saved["warnings"][0]["fast"]
    loaded = (await api.get("/show", params={"song": "Party/a.flac"})).json()
    assert loaded["show"]["tracks"][0]["rows"][0] == strobe and loaded["warnings"] == saved["warnings"]
    listed = (await api.get("/beat")).json()
    assert (listed["songs"], listed["timed"]) == (["b.mp3", "Party/a.flac"], ["Party/a.flac"])

    stale = await api.put("/show", params={"song": "Party/a.flac"}, json={"tracks": [], "revision": 0})
    assert stale.status_code == 409 and "somewhere else" in stale.json()["detail"]
    gone = await api.delete("/show", params={"song": "Party/a.flac", "revision": 1})
    assert gone.status_code == 204 and (await api.get("/beat")).json()["timed"] == []


@pytest.mark.parametrize("song", ["../b.mp3", "nothing.mp3", "b.mp3.show.json", ""])
async def test_only_songs_have_shows_and_can_be_heard(api, song: str) -> None:
    where = {"song": song}
    replies = [
        await api.get("/show", params=where),
        await api.put("/show", params=where, json={}),
        await api.delete("/show", params={**where, "revision": 0}),
        await api.get("/song/audio", params=where),
        await api.post("/show/play", json=where),
        await api.post("/show/preview", json={**where, "position": 0, "playing": False}),
    ]
    assert [reply.status_code for reply in replies] == [422] * 6


async def test_the_page_can_hear_part_of_a_song(api) -> None:
    whole = await api.get("/song/audio", params={"song": "Party/a.flac"})
    assert (whole.status_code, whole.headers["content-type"], whole.content) == (200, "audio/flac", b"0123456789")
    part = await api.get("/song/audio", params=SONG, headers={"Range": "bytes=3-5"})
    assert (part.status_code, part.headers["content-type"], part.content) == (206, "audio/mpeg", b"345")


async def test_a_page_that_edits_leads_the_lights(api, strips) -> None:
    async def tell(position: float, playing: bool = False, **more):
        return await api.post("/show/preview", json={**SONG, "position": position, "playing": playing, **more})

    strip = strips[ADDRESS]
    await api.post(f"/lights/{ADDRESS}", json={"color": "orange"})
    saved = await save(api, every([1000, 2000, RED, None]))
    assert (await tell(1500)).status_code == 200
    await until(lambda: set(shown(strip)) == {RED})
    assert (await tell(1500)).json() == {"lights": {ADDRESS: None}}
    await save(api, every([1000, 2000, BLUE, None]), revision=saved["revision"])
    await until(lambda: set(shown(strip)) == {BLUE})
    await tell(1950, playing=True)
    await until(lambda: set(shown(strip)) == {BLACK})

    game = await api.post(f"/lights/{ADDRESS}/live", json={"colors": [RED] * 15})
    assert game.status_code == 422 and "timed song" in game.json()["detail"]
    other = await api.post("/show/preview", json={"song": "Party/a.flac", "position": 0, "playing": False})
    assert other.status_code == 422 and "another page" in other.json()["detail"]

    assert (await api.post("/show/preview/stop")).status_code == 204
    assert set(shown(strip)) == {"#ff7f00"}


@pytest.mark.parametrize("light", [None, ADDRESS])
async def test_a_song_on_the_computer_ends_the_preview(api, scripts: list[FakeScript], strips, light) -> None:  # noqa: F811
    await save(api, every([0, 2000, RED, None]))
    await api.post("/show/preview", json={**SONG, "position": 5, "playing": False})
    await until(lambda: strips[ADDRESS].on and set(shown(strips[ADDRESS])) == {RED})
    assert (await api.post("/beat", json={**SONG, "light": light})).status_code == 200
    assert not strips[ADDRESS].on, "the light is back to how it was before the song starts"
    assert len(scripts) == 1


async def test_a_page_that_disappears_lets_go_of_the_lights(api, strips) -> None:
    await save(api, every([0, 2000, RED, None]))
    body = {**SONG, "position": 5, "playing": False}
    for _ in range(4):
        await api.post("/show/preview", json=body)
        await asyncio.sleep(0.15)
        assert set(shown(strips[ADDRESS])) == {RED}
    await until(lambda: not strips[ADDRESS].on)
    await api.post("/show/preview", json=body)
    await until(lambda: strips[ADDRESS].on and set(shown(strips[ADDRESS])) == {RED})


async def test_a_show_plays_on_the_computer(api, scripts: list[FakeScript], strips) -> None:  # noqa: F811
    await save(api, every([1000, 2000, RED, None]), every([1000, 2000, BLUE, None], light=OTHER))
    started = (await api.post("/show/play", json=SONG)).json()
    assert (started["phase"], started["song"], started["show"], started["light"]) == ("starting", "b.mp3", True, None)
    await until(lambda: scripts)
    command = scripts[0].command
    args = beat.arguments(command[command.index("--script") + 2 :])  # the real script must accept what it is given
    assert args.clock and args.volume_from_stdin and args.song.name == "b.mp3"
    await scripts[0].say("Playing b.mp3. Ctrl+C stops.")
    await scripts[0].say("At 0.950")
    assert (await api.get("/beat")).json()["phase"] == "playing"
    await until(lambda: set(shown(strips[ADDRESS])) == {RED} and set(shown(strips[OTHER])) == {BLUE})
    refused = await api.post("/show/preview", json={**SONG, "position": 0, "playing": False})
    assert refused.status_code == 422 and "stop it first" in refused.json()["detail"]
    await scripts[0].exit(0)
    await until(lambda: not strips[ADDRESS].on and not strips[OTHER].on)
    await asyncio.sleep(0.05)
    done = (await api.get("/beat")).json()
    assert (done["phase"], done["show"], done["error"], done["problems"]) == ("idle", False, None, [])


async def test_stopping_a_show_puts_the_lights_back(api, scripts: list[FakeScript], strips) -> None:  # noqa: F811
    await save(api, every([0, 2000, RED, None]))
    await api.post("/show/play", json=SONG)
    assert (await api.post("/beat/stop")).json()["phase"] == "idle"  # while getting the lights ready
    assert scripts == [] or scripts[0].signals
    before = len(scripts)
    await api.post("/show/play", json=SONG)
    await until(lambda: len(scripts) > before)
    await scripts[-1].say("Playing b.mp3.")
    await until(lambda: set(shown(strips[ADDRESS])) == {RED})
    assert (await api.post("/beat/stop")).json()["phase"] == "idle"
    assert not strips[ADDRESS].on and scripts[-1].signals


async def test_a_show_without_any_of_its_lights_says_so(api, scripts: list[FakeScript], strips) -> None:  # noqa: F811
    assert (await api.post("/show/play", json=SONG)).status_code == 422, "there is no show yet"
    await save(api, every(light="99:99:99:99:99:99"))
    await api.post("/show/play", json=SONG)
    async with asyncio.timeout(2):
        while (now := (await api.get("/beat")).json())["phase"] != "idle":
            await asyncio.sleep(0.01)
    assert now["error"].startswith("Desk: ") and scripts == []


async def test_a_song_is_analysed_once(api, scripts: list[FakeScript]) -> None:  # noqa: F811
    async def communicate(self) -> tuple[bytes, bytes]:
        return b'{"duration": 2.5, "beats": [0.5, 1.0], "peaks": [0, 100]}', b""

    FakeScript.communicate, FakeScript.returncode = communicate, 0  # type: ignore[attr-defined]
    try:
        for _ in range(2):
            reply = await api.get("/song/analysis", params=SONG)
            assert reply.json() == {"duration": 2.5, "beats": [0.5, 1.0], "peaks": [0, 100]}
    finally:
        del FakeScript.communicate, FakeScript.returncode  # type: ignore[attr-defined]
    assert len(scripts) == 1 and "--analyse" in scripts[0].command
