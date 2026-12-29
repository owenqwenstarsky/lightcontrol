"""Live pictures: quick, in a sensible order, and gone without a trace afterwards."""

from __future__ import annotations

import asyncio

import httpx
import pytest

from lightcontrol import InvalidRequestError, Light, LightConnectionError, live, sync
from lightcontrol.api import create_app

from .fake import FakeStrip

BLACK, GREEN, RED, BLUE = "#000000", "#00ff00", "#ff0000", "#0000ff"


def picture(places: dict[int, str]) -> list[str]:
    return [places.get(at, BLACK) for at in range(15)]


def shown(strip: FakeStrip) -> list[str]:
    assert strip.on and strip.mode is None
    return ["#" + bytes(segment[1:]).hex() for segment in strip.segments]


async def until(right, seconds: float = 2.0) -> None:
    async with asyncio.timeout(seconds):
        while not right():
            await asyncio.sleep(0.005)


@pytest.fixture
async def light():
    async with Light("H617A", scan_timeout=0.01) as light:
        yield light


async def test_a_picture_shows_and_the_light_goes_back_to_how_it_was(light: Light, strip: FakeStrip) -> None:
    await light.set(color="orange", brightness=40)
    await light.set_segments([1, 2], color="blue", brightness=20)
    before, queries = await light.refresh(), [list(segment) for segment in strip.segments]
    async with light.live() as show:
        show.show(picture({3: GREEN, 9: RED}))
        await until(lambda: shown(strip) == picture({3: GREEN, 9: RED}))
        assert strip.brightness == 40 and strip.segments[0][0] == 100, "a dimmed segment must not hide the player"
    assert strip.segments == queries and light.state == before


@pytest.mark.parametrize("mode", ["off", "white", "mixed", "scene", "pattern", "layered", "painting"])
async def test_whatever_was_on_comes_back(light: Light, strip: FakeStrip, mode: str) -> None:
    match mode:
        case "white":
            await light.set_white(3000)
        case "mixed":
            await light.set_white(3000)
            await light.set_segments([4, 5], color="blue")
        case "scene":
            await light.set_scene("Sunrise")
        case "pattern":
            await light.set_pattern("Prism", speed=77)
        case "layered":
            await light.set_pattern("Embers")
        case "painting":
            await light.paint([RED, BLUE], motion="twinkle", speed=5)
    before, uploads = await light.refresh(), len(strip.uploads)
    show = light.live()
    await show.start()
    show.show(picture({0: GREEN}))
    await until(lambda: strip.segments[0][1:] == [0, 255, 0])
    assert await show.stop() is True
    assert await light.refresh() == before and strip.on == (mode != "off")
    if mode in ("pattern", "layered", "painting"):
        assert strip.uploads[-1] == strip.uploads[uploads - 1]


async def test_a_look_the_light_cannot_describe_is_admitted(light: Light, strip: FakeStrip) -> None:
    await light.turn_on()
    strip.mode = b"\x0a\xc8\x00"  # a design from the Govee app
    async with Light("H617A", scan_timeout=0.01) as other:
        show = other.live()
        await show.start()
        assert await show.stop() is False


async def test_a_step_lights_the_new_place_before_darkening_the_old(light: Light, strip: FakeStrip) -> None:
    async with light.live() as show:
        show.show(picture({5: GREEN}))
        await until(lambda: shown(strip) == picture({5: GREEN}))
        sent, strip.delay = len(strip.commands), 0.02
        show.show(picture({6: GREEN}))
        await until(lambda: len(strip.commands) > sent)
        assert shown(strip) == picture({5: GREEN, 6: GREEN})
        await until(lambda: shown(strip) == picture({6: GREEN}))
        assert len(strip.commands) == sent + 2, "one colour each, not the whole strip again"
        strip.delay = 0


async def test_a_change_during_a_command_keeps_that_order(light: Light, strip: FakeStrip) -> None:
    async with light.live() as show:
        show.show(picture({5: GREEN}))
        await until(lambda: shown(strip) == picture({5: GREEN}))
        strip.delay = 0.04
        show.show(picture({6: GREEN}))
        await asyncio.sleep(0.01)  # the green for 6 is on its way
        show.show(picture({7: GREEN}))
        dark = False
        while shown(strip) != picture({7: GREEN}):
            dark |= GREEN not in shown(strip)
            await asyncio.sleep(0.005)
        assert not dark, "the player must never vanish"
        strip.delay = 0


async def test_constant_movement_does_not_hold_up_the_dark(
    light: Light, strip: FakeStrip, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(live, "_OVERDUE", 0.1)  # five commands, as on a real light
    async with light.live() as show:
        strip.delay = 0.02
        for n in range(60):  # a new place for every command there is time for
            show.show(picture({n % 15: GREEN}))
            await asyncio.sleep(0.02)
            if n > 30:
                assert BLACK in shown(strip)
        strip.delay = 0


async def test_pictures_are_skipped_rather_than_queued(light: Light, strip: FakeStrip) -> None:
    async with light.live() as show:
        show.show(picture({}))
        await until(lambda: shown(strip) == picture({}))
        sent, strip.delay = len(strip.commands), 0.02
        for n in range(100):
            show.show(picture({n % 15: GREEN, 14 - n % 15: RED}))
            await asyncio.sleep(0.001)
        show.show(picture({0: BLUE}))
        await until(lambda: shown(strip) == picture({0: BLUE}), 0.2)
        assert len(strip.commands) - sent < 25
        strip.delay = 0


async def test_an_unchanged_picture_keeps_the_light_connected(
    light: Light, strip: FakeStrip, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(live, "_REPEAT", 0.01)
    async with light.live() as show:
        light._known.link.idle_release = 0.5
        show.show(picture({1: GREEN}))
        await asyncio.sleep(0.8)
        assert len(strip.clients) == 1 and strip.clients[0].is_connected


async def test_something_else_drawing_over_it_is_drawn_over_again(light: Light, strip: FakeStrip) -> None:
    async with light.live() as show:
        show.show(picture({1: GREEN}))
        await until(lambda: shown(strip) == picture({1: GREEN}))
        await light.set_color("blue")
        show.show(picture({1: GREEN}))
        await until(lambda: shown(strip) == picture({1: GREEN}))


async def test_a_lost_connection_is_reported_and_mended(light: Light, strip: FakeStrip, monkeypatch) -> None:
    monkeypatch.setattr(live, "_RETRY", 0.01)
    monkeypatch.setattr("lightcontrol.light._LIVE_REPLY", 0.05)
    async with light.live() as show:
        show.show(picture({1: GREEN}))
        await until(lambda: shown(strip) == picture({1: GREEN}))
        strip.clients[-1].drop()
        show.show(picture({2: GREEN}))
        await until(lambda: shown(strip) == picture({2: GREEN}))
        strip.deaf = True
        show.show(picture({3: GREEN}))
        await until(lambda: show._error is not None)
        with pytest.raises(LightConnectionError, match="did not answer"):
            show.show(picture({4: GREEN}))
        strip.deaf = False
        await until(lambda: shown(strip) == picture({4: GREEN}), 5)


async def test_the_picture_must_fit(light: Light) -> None:
    async with light.live() as show:
        with pytest.raises(InvalidRequestError, match="give 15 colours"):
            show.show([RED])
        with pytest.raises(InvalidRequestError):
            show.show(["nonsense"] * 15)


def test_without_async(strip: FakeStrip) -> None:
    with sync.Light("H617A", scan_timeout=0.01) as light, light.live() as show:
        show.show(picture({4: RED}))


# Over the API


@pytest.fixture
async def api():
    app = create_app(scan_timeout=0.01, live_timeout=0.3)
    async with (
        app.router.lifespan_context(app),
        httpx.AsyncClient(transport=httpx.ASGITransport(app), base_url="http://test") as client,
    ):
        yield client


async def test_a_game_over_the_api(api, strip: FakeStrip) -> None:
    await api.post("/lights/H617A", json={"color": "blue"})
    for at in range(4):
        reply = await api.post("/lights/H617A/live", json={"colors": picture({at: GREEN})})
        assert reply.status_code == 204, reply.text
    await until(lambda: shown(strip) == picture({3: GREEN}))
    reply = await api.post("/lights/H617A/live/stop")
    assert reply.json()["restored"] is True and reply.json()["state"]["color"] == BLUE
    assert set(shown(strip)) == {BLUE}
    assert (await api.post("/lights/H617A/live/stop")).json()["restored"] is True, "stopping twice is harmless"


async def test_a_page_that_disappears_does_not_leave_its_game_behind(api, strip: FakeStrip) -> None:
    await api.post("/lights/H617A", json={"color": "blue"})
    for _ in range(4):  # as long as pictures come, it goes on
        await api.post("/lights/H617A/live", json={"colors": picture({3: GREEN})})
        await asyncio.sleep(0.15)
        assert shown(strip) == picture({3: GREEN})
    await until(lambda: set(shown(strip)) == {BLUE})
    await api.post("/lights/H617A/live", json={"colors": picture({5: GREEN})})
    await until(lambda: shown(strip) == picture({5: GREEN}))


async def test_stopping_the_server_ends_the_game(strip: FakeStrip) -> None:
    app = create_app(scan_timeout=0.01)
    async with (
        app.router.lifespan_context(app),
        httpx.AsyncClient(transport=httpx.ASGITransport(app), base_url="http://test") as client,
    ):
        await client.post("/lights/H617A/live", json={"colors": picture({3: GREEN})})
        await until(lambda: strip.segments[3][1:] == [0, 255, 0])
    assert not strip.on and set(bytes(segment[1:]) for segment in strip.segments) == {b"\xff\xff\xff"}
    assert not strip.clients[-1].is_connected


async def test_pictures_that_do_not_fit_are_refused(api, strip: FakeStrip) -> None:
    for colors in ([RED], ["nonsense"] * 15):
        assert (await api.post("/lights/H617A/live", json={"colors": colors})).status_code == 422
    assert (await api.post("/lights/H617A/live", json={"colours": [RED]})).status_code == 422
