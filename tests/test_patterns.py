from __future__ import annotations

from dataclasses import replace

import pytest

from lightcontrol import InvalidRequestError, Light, patterns
from lightcontrol._engine.models.registry import MODELS
from lightcontrol._engine.models.vocab import EffectKind
from lightcontrol._engine.runtime import intents
from lightcontrol.colors import parse_color

from .fake import FakeStrip

LIGHTS = 15  # on the pretend H617A
NAMES = [pattern.name for pattern in patterns.catalogue(LIGHTS, layers=True)]


def painted_lights(body: bytes) -> tuple[int, int, list[str]]:
    """Read an uploaded painting: motion, speed and each light's colour. A kind, motion, speed, brightness, background
    and number of groups, then for each group its size, colour and lights."""
    assert body[0] == 3 and body[3] == 100 and body[4:7] == b"\0\0\0"
    colors, at = {}, 8
    for _ in range(body[7]):
        size = body[at]
        colors |= dict.fromkeys(body[at + 4 : at + 4 + size], "#" + body[at + 1 : at + 4].hex())
        at += 4 + size
    assert sorted(colors) == list(range(LIGHTS)), "every light is painted once"
    return body[1], body[2], [colors[n] for n in range(LIGHTS)]


async def test_every_light_gets_its_own_colour(strip: FakeStrip) -> None:
    colors = [f"#{n:02x}{255 - n:02x}80" for n in range(LIGHTS)]
    async with Light("H617A", scan_timeout=0.01) as light:
        assert light.light_count == LIGHTS
        assert await light.paint(colors, motion="backward", speed=70)
        assert painted_lights(strip.uploads[-1]) == (10, 70, colors)
        state = await light.refresh()
        assert strip.on and state.on and state.confirmed
        assert (state.mode, state.effect, state.painting) == (
            "painting",
            None,
            patterns.Painting(tuple(colors), "backward", 70),
        )
        await light.set_brightness(30)
        assert light.state.mode == "painting"
        await light.set_color("red")
        assert (light.state.mode, light.state.painting) == ("static", None)


async def test_fewer_colours_repeat(strip: FakeStrip) -> None:
    async with Light("H617A", scan_timeout=0.01) as light:
        await light.paint(["red", "blue"])
    assert painted_lights(strip.uploads[-1])[2] == (["#ff0000", "#0000ff"] * 8)[:LIGHTS]


@pytest.mark.parametrize("name", NAMES)
async def test_every_pattern_starts(strip: FakeStrip, name: str) -> None:
    async with Light("H617A", scan_timeout=0.01) as light:
        assert name in [pattern.name for pattern in light.patterns]
        assert await light.set_pattern(name.upper())
        state = await light.refresh()
        assert (state.mode, state.effect) == ("pattern", name)
        if state.painting is not None:
            assert painted_lights(strip.uploads[-1])[2] == list(state.painting.colors)
        else:
            assert strip.uploads[-1][0] == 2


def test_the_red_meteor_storm_only_differs_in_colour() -> None:
    storm, red = patterns.layered("Meteor Storm", LIGHTS), patterns.layered("Red Meteor Storm", LIGHTS)
    assert storm is not None and red is not None
    assert [replace(layer, palette=()) for layer in red[1]] == [replace(layer, palette=()) for layer in storm[1]]
    assert all(r > 2 * max(g, b) for layer in red[1] for r, g, b in layer.palette)


async def test_a_surprise_can_be_brought_back(strip: FakeStrip) -> None:
    async with Light("H617A", scan_timeout=0.01) as light:
        await light.set_pattern("surprise")
        first = light.state
        assert first.effect is not None and first.effect.startswith("Surprise ")
        await light.set_pattern("Prism", speed=5)
        assert light.state.painting is not None and light.state.painting.speed == 5
        await light.set_pattern(first.effect)
        assert light.state == first


@pytest.mark.parametrize("count", [1, 2, 7, 30, 200])
def test_surprises_are_varied_and_never_dark(count: int) -> None:
    made = [patterns.painted(f"Surprise {seed}", count) for seed in range(300)]
    paintings = [each[1] for each in made if each is not None]
    assert len(paintings) == 300 and all(len(each.colors) == count for each in paintings)
    assert all(max(max(parse_color(color)) for color in each.colors) > 30 for each in paintings)
    assert {each.motion for each in paintings} >= {"forward", "backward", "twinkle"}
    if count > 5:
        assert len({each.colors for each in paintings}) > 290


async def test_mistakes_send_nothing(strip: FakeStrip) -> None:
    async with Light("H617A", scan_timeout=0.01) as light:
        for wrong, message in (
            (light.paint([]), "at least one"),
            (light.paint(["red"] * 16), "15 lights"),
            (light.paint(["reddish"]), "not a colour"),
            (light.paint(["red"], motion="sideways"), "forward"),
            (light.paint(["red"], speed=101), "speed"),
            (light.set_pattern("Prisn"), "prism"),
            (light.set_pattern("Embers", speed=3), "no speed"),
        ):
            with pytest.raises(InvalidRequestError, match=message):
                await wrong
    assert strip.uploads == [] and not strip.on


def test_every_paintable_model_can_show_every_pattern() -> None:
    checked = 0
    limited = set()
    for product in MODELS.values():
        for model in product.variants:
            light = Light("any")
            light._device = type("Known", (), {"identity": type("Identity", (), {"current": model})})()  # type: ignore[assignment]
            count = light.light_count
            assert bool(count) == bool(light.patterns) == bool(light.motions)
            if count and "twinkle" not in light.motions:
                limited.add(model.sku)
            for pattern in light.patterns:
                checked += 1
                if pattern.motion is None:
                    found = patterns.layered(pattern.name, count)
                    code = model.effects[EffectKind.LAYERED].default_code
                    assert found is not None and code is not None
                    assert intents.frames(model, intents.LayeredEffect(found[1], code))
                else:
                    assert len(pattern.colors) == count and pattern.motion in light.motions
                    assert parse_color(pattern.colors[0])
    assert checked > 300 and limited  # lamps without every motion are among them


@pytest.mark.parametrize("sku", [sku for sku, product in MODELS.items() if product.variants[-1].paint is not None])
def test_every_paintable_model_builds_a_painting(sku: str) -> None:
    model = MODELS[sku].variants[-1]
    light = Light("any")
    light._device = type("Known", (), {"identity": type("Identity", (), {"current": model})})()  # type: ignore[assignment]
    for pattern in light.patterns[:3]:
        assert pattern.motion is not None
        assert intents.frames(model, light._painting_intent(patterns.Painting(pattern.colors, pattern.motion, 40)))
