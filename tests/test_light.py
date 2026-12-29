from __future__ import annotations

import asyncio

import pytest
from bleak.exc import BleakError
from bleak_retry_connector import BleakNotFoundError

from lightcontrol import (
    CommandRejectedError,
    InvalidRequestError,
    Light,
    LightConnectionError,
    LightError,
    discover,
)
from lightcontrol import light as light_module

from .fake import ADDRESS, NAME, FakeClient, FakeStrip, frame

QUICK = 0.01  # seconds


def quick(target: str = ADDRESS) -> Light:
    return Light(target, scan_timeout=QUICK)


async def test_connecting_reads_what_the_light_is_and_is_doing(strip: FakeStrip) -> None:
    strip.on, strip.brightness = True, 70
    strip.segments = [[100, 255, 0, 0] for _ in strip.segments]
    async with quick() as light:
        assert (light.address, light.name, light.model, light.firmware) == (ADDRESS, NAME, "H617A", "1.06.10")
        assert light.segment_count == 15
        assert light.kelvin_range == (2000, 9000)
        assert {"rgb", "scene", "segment_rgb"} <= light.capabilities
        assert "Sunrise" in light.scenes and "energetic" in light.music_modes and light.video_modes == ()
        state = light.state
        assert (state.on, state.brightness, state.color, state.mode) == (True, 70, "#ff0000", "static")
    assert strip.commands == []  # connecting changes nothing
    assert not light.connected and not strip.clients[0].is_connected


async def test_on_and_off(strip: FakeStrip) -> None:
    async with quick() as light:
        assert await light.turn_on() is True
        assert strip.on and light.state.on
        assert await light.turn_off() is True
        assert not strip.on and light.state.on is False
    assert strip.commands == [frame(0x33, 0x01, 1), frame(0x33, 0x01, 0)]


async def test_toggle_goes_by_the_light_rather_than_memory(strip: FakeStrip) -> None:
    async with quick() as light:
        strip.on = True  # switched on by its remote
        await light.toggle()
        assert strip.on is False


async def test_a_change_switches_the_light_on_only_when_it_is_off(strip: FakeStrip) -> None:
    async with quick() as light:
        await light.set_brightness(40)
        await light.set_brightness(50)
    assert strip.commands == [frame(0x33, 0x01, 1), frame(0x33, 0x04, 40), frame(0x33, 0x04, 50)]


async def test_color_white_and_brightness(strip: FakeStrip) -> None:
    strip.on = True
    async with quick() as light:
        await light.set(color="#ff8800", brightness=25)
        assert strip.segments[0] == [100, 0xFF, 0x88, 0x00]
        assert (light.state.color, light.state.kelvin, light.state.brightness) == ("#ff8800", None, 25)
        await light.set_white(4000)
        assert (light.state.color, light.state.kelvin) == (None, 4000)
    assert strip.commands[-1] == frame(0x33, 5, 0x15, 1, 255, 255, 255, 0x0F, 0xA0, 0xFF, 0xD5, 0xA1, 0xFF, 0x7F)


async def test_segments(strip: FakeStrip) -> None:
    strip.on = True
    async with quick() as light:
        assert await light.set_segments([1, 15], color="blue", brightness=30) is True
        state = light.state
    assert strip.segments[0] == strip.segments[14] == [30, 0, 0, 255]
    assert strip.segments[1] == [100, 255, 255, 255]
    assert (state.segments[0].color, state.segments[0].brightness, state.segments[1].brightness) == ("#0000ff", 30, 100)
    assert state.color is None  # no longer one colour


async def test_scenes_and_music(strip: FakeStrip) -> None:
    async with quick() as light:
        await light.set_scene("  sunRISE ")
        assert (light.state.mode, light.state.effect, light.state.segments) == ("scene", "Sunrise", ())
        await light.set_music("Energetic", sensitivity=50)
        assert (light.state.mode, light.state.effect) == ("music", "energetic")
        assert strip.commands[-1] == frame(0x33, 5, 0x13, 5, 50)
        await light.set_color("red")
        assert (light.state.mode, light.state.effect, light.state.color) == ("static", None, "#ff0000")


@pytest.mark.parametrize(
    ("change", "message"),
    [
        ({}, "nothing to change"),
        ({"color": "red", "kelvin": 3000}, "only one of"),
        ({"on": False, "brightness": 5}, "on=False"),
        ({"brightness": 0}, "1 to 100"),
        ({"brightness": 101}, "1 to 100"),
        ({"color": "nope"}, "not a colour"),
        ({"kelvin": 1000}, "2000 to 9000"),
        ({"scene": "sunrize"}, "did you mean sunrise"),
        ({"scene": "sunrise", "scene_speed": 99}, "speed 99"),
        ({"scene_speed": 1}, "needs a scene"),
        ({"music": "energetic", "sensitivity": 500}, "0 to 100"),
        ({"sensitivity": 5}, "needs a music mode"),
        ({"video": "movie"}, "has no video modes"),
    ],
)
async def test_a_bad_change_sends_nothing(strip: FakeStrip, change: dict, message: str) -> None:
    async with quick() as light:
        with pytest.raises(InvalidRequestError, match=message):
            await light.set(**change)
    assert strip.commands == []


async def test_bad_segments_and_parts_send_nothing(strip: FakeStrip) -> None:
    async with quick() as light:
        for segments, change in (([], {"color": "red"}), ([0], {"color": "red"}), ([16], {"color": "red"}), ([1], {})):
            with pytest.raises(InvalidRequestError):
                await light.set_segments(segments, **change)
        with pytest.raises(InvalidRequestError, match="no parts"):
            await light.set_part("top", True)
    assert strip.commands == []


async def test_a_refused_command_raises(strip: FakeStrip) -> None:
    async with quick() as light:
        strip.refuse = True
        with pytest.raises(CommandRejectedError):
            await light.turn_on()
        assert light.state.on is False


async def test_it_disconnects_when_idle_and_reconnects_when_used(strip: FakeStrip) -> None:
    light = Light(ADDRESS, scan_timeout=QUICK, idle_timeout=QUICK)
    await light.turn_on()
    await asyncio.sleep(QUICK * 10)
    assert not light.connected
    strip.on = False  # changed while we were away
    await light.set_brightness(10)
    assert strip.on and len(strip.clients) == 2
    await light.close()


async def test_it_reconnects_after_losing_the_light(strip: FakeStrip) -> None:
    async with quick() as light:
        strip.clients[0].drop()
        assert not light.connected
        assert await light.turn_on() is True
        assert len(strip.clients) == 2


async def test_it_scans_again_when_the_system_has_forgotten_the_light(strip, scanner, monkeypatch) -> None:
    attempts = []

    async def connect(_found, on_lost):
        attempts.append(1)
        if len(attempts) == 1:
            raise BleakNotFoundError("gone")
        return FakeClient(strip, on_lost)

    monkeypatch.setattr(light_module, "open_connection", connect)
    async with quick() as light:
        assert light.connected
    assert len(attempts) == 2 and scanner.scans == 2


async def test_a_failed_connection_is_reported(monkeypatch) -> None:
    async def connect(_found, _on_lost):
        raise BleakError("out of range")

    monkeypatch.setattr(light_module, "open_connection", connect)
    with pytest.raises(LightConnectionError, match="out of range"):
        await quick().turn_on()


async def test_it_scans_again_when_the_light_could_not_be_identified(scanner) -> None:
    # An H6008 says which version it is in its advertisement, and this one has not yet.
    scanner.nearby = [(ADDRESS, "ihoment_H6008_EEFF", -50)]
    light = quick()
    for scans in (1, 2):
        with pytest.raises(LightConnectionError, match="protocol ID"):
            await light.turn_on()
        assert scanner.scans == scans and not light.connected


async def test_a_discovered_light_is_used_without_scanning_again(scanner) -> None:
    (found,) = await discover(QUICK)
    async with Light(found) as light:
        assert light.name == NAME
    assert scanner.scans == 1


async def test_commands_at_the_same_time_share_one_connection(strip: FakeStrip) -> None:
    light = quick()
    await asyncio.gather(light.set_color("red"), light.set_brightness(20))
    assert len(strip.clients) == 1
    assert strip.on and strip.brightness == 20 and strip.segments[0][1:] == [255, 0, 0]
    await light.close()


async def test_the_model_can_be_given_when_the_name_does_not_tell(scanner) -> None:
    scanner.nearby = [(ADDRESS, "Desk", -50)]
    with pytest.raises(InvalidRequestError, match="pass model="):
        await quick().connect()
    async with Light(ADDRESS, model="h617a", scan_timeout=QUICK) as light:
        assert light.model == "H617A"
    with pytest.raises(InvalidRequestError, match="not a supported model"):
        Light(ADDRESS, model="H0000")


def test_state_needs_a_connection() -> None:
    with pytest.raises(LightError, match="connect"):
        _ = Light(ADDRESS).state


async def test_offered_scene_speeds_are_ones_the_light_takes() -> None:
    async with Light("H617A", scan_timeout=0.01) as light:
        scenes = light._resolved.scenes
        assert scenes is not None and light.scene_speeds
        by_label = {scene.label: scene for scene in scenes.by_name.values()}
        for label, speed in light.scene_speeds.items():
            assert speed.low < speed.high
            assert by_label[label].accepts_speed(speed.low) and by_label[label].accepts_speed(speed.high)
            assert speed.default is None or speed.low <= speed.default <= speed.high
