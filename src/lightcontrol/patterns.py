"""Patterns for lights that can show many colours at once.

A painted pattern gives every light along the strip its own colour, and one motion. A layered one stacks moving layers,
such as meteors in different colours. Either is uploaded once and then runs on the light itself, so it is smooth and
needs no connection.
"""

from __future__ import annotations

import colorsys
import math
import random
import re
import secrets
from collections.abc import Callable, Iterator, Sequence
from dataclasses import dataclass, replace

from ._engine.models.layer_patterns import bloom_layers, shower_layers, stack_layers
from ._engine.models.layered_presets import LayeredLayerSpec, LayeredMovementSpec, rgbic_layers
from ._engine.protocol.frame import SharedValues, pack
from ._engine.protocol.writers.effect_bodies import Layer, Movement
from .colors import Rgb, to_hex

# What painted lights can do, and the engine's name for it.
MOTIONS = {
    "forward": "clockwise",
    "backward": "counter_clockwise",
    "twinkle": "twinkle",
    "breathe": "breathe",
    "blend": "gradient",
    "cycle": "cycle",
}
SURPRISE = "Surprise"

_BLACK: Rgb = (0, 0, 0)
_WHITE: Rgb = (255, 255, 255)


@dataclass(frozen=True)
class Painting:
    """A colour for each light along the strip, and how they move."""

    colors: tuple[str, ...]  # "#rrggbb"
    motion: str  # one of MOTIONS
    speed: int  # 0 to 100


@dataclass(frozen=True)
class Pattern:
    name: str
    description: str
    colors: tuple[str, ...]  # what it looks like: every light of a painted pattern, or the colours of a layered one
    motion: str | None  # None for layered patterns, which move in their own ways
    speed: int | None


# Colour helpers


def _hsv(hue: float, saturation: float = 1.0, value: float = 1.0) -> Rgb:
    """Hue in turns, so that 0 and 1 are both red."""
    red, green, blue = colorsys.hsv_to_rgb(hue % 1, min(1.0, max(0.0, saturation)), min(1.0, max(0.0, value)))
    return round(red * 255), round(green * 255), round(blue * 255)


def _mix(one: Rgb, other: Rgb, share: float) -> Rgb:
    red, green, blue = (round(a + (b - a) * share) for a, b in zip(one, other, strict=True))
    return red, green, blue


def _loop(count: int, *stops: Rgb) -> list[Rgb]:
    """Blend through the stops and back to the first, so the ends join up when the pattern moves."""
    colors = []
    for n in range(count):
        at, share = divmod(n / count * len(stops), 1)
        colors.append(_mix(stops[int(at)], stops[(int(at) + 1) % len(stops)], share))
    return colors


def _hue_loop(count: int, hues: Sequence[float]) -> Iterator[tuple[int, float]]:
    """Each light and its hue, going around the colour wheel from one to the next, the shorter way."""
    for n in range(count):
        at, share = divmod(n / count * len(hues), 1)
        start, end = hues[int(at)], hues[(int(at) + 1) % len(hues)]
        yield n, start + ((end - start + 0.5) % 1 - 0.5) * share


def _wave(n: int, count: int, times: int, shift: float = 0.0) -> float:
    """A wave from 0 to 1 that repeats a whole number of times along the strip."""
    return (1 + math.sin(2 * math.pi * (n / count * times + shift))) / 2


def _comets(count: int, colors: Sequence[Rgb], base: Rgb = _BLACK, fade: float = 0.5) -> list[Rgb]:
    """Evenly spaced heads, each with a tail behind it that fades into the background."""
    space = count / len(colors)
    lights = []
    for n in range(count):
        which = int(n / space)
        behind = math.ceil((which + 1) * space) - 1 - n
        color = _mix(colors[which], _WHITE, 0.4) if behind == 0 else colors[which]
        lights.append(_mix(base, color, fade**behind))
    return lights


def _sparks(count: int, base: Sequence[Rgb], sparks: Sequence[Rgb], every: int, seed: int) -> list[Rgb]:
    """Scatter bright points over a background, the same way each time."""
    lights, chance = list(base), random.Random(seed)
    for at, n in enumerate(chance.sample(range(count), max(1, count // every))):
        lights[n] = sparks[at % len(sparks)]
    return lights


# Painted patterns: a colour for each of `count` lights


def _prism(count: int) -> list[Rgb]:
    return [_hsv(n / count) for n in range(count)]


def _nebula(count: int) -> list[Rgb]:
    gas = [_hsv(0.72 + 0.16 * _wave(n, count, 2), 1, 0.12 + 0.6 * _wave(n, count, 3, 0.2) ** 2) for n in range(count)]
    return _sparks(count, gas, [_WHITE, (150, 220, 255), (255, 170, 230)], 6, seed=4)


def _aurora(count: int) -> list[Rgb]:
    return [_hsv(0.36 + 0.4 * _wave(n, count, 1) ** 2, 1, 0.2 + 0.8 * _wave(n, count, 3, 0.4)) for n in range(count)]


def _lava(count: int) -> list[Rgb]:
    heat = [_wave(n, count, 2) * 0.6 + _wave(n, count, 5, 0.3) * 0.4 for n in range(count)]
    return [_hsv(0.12 * each**2, 1, 0.12 + 0.88 * each**1.5) for each in heat]


def _ocean(count: int) -> list[Rgb]:
    depth = [_wave(n, count, 2) * 0.7 + _wave(n, count, 3, 0.6) * 0.3 for n in range(count)]
    return [_hsv(0.64 - 0.14 * each, 1 - 0.75 * max(0, each - 0.75) * 4, 0.15 + 0.85 * each) for each in depth]


def _comet_race(count: int) -> list[Rgb]:
    return _comets(count, [(0, 220, 255), (255, 0, 140), (255, 170, 0)], fade=0.55)


def _strands(count: int, one: Rgb, other: Rgb, times: int) -> list[Rgb]:
    """Two colours that take turns. They pass through darkness, since mixing opposite colours makes grey."""
    lights = []
    for n in range(count):
        front = _wave(n, count, times)
        a, b = _mix(_BLACK, one, front**3), _mix(_BLACK, other, (1 - front) ** 3)
        lights.append((min(255, a[0] + b[0]), min(255, a[1] + b[1]), min(255, a[2] + b[2])))
    return lights


def _double_helix(count: int) -> list[Rgb]:
    return _strands(count, (255, 0, 122), (0, 255, 255), 3)


def _cyberpunk(count: int) -> list[Rgb]:
    neon = ((255, 0, 110), (255, 0, 110), _BLACK, (0, 240, 255), (0, 240, 255), _BLACK, (130, 0, 255), _BLACK)
    whole = max(1, round(count / len(neon)))
    return [neon[int(n / count * whole * len(neon)) % len(neon)] for n in range(count)]


def _fireflies(count: int) -> list[Rgb]:
    return _sparks(count, [(0, 14, 5)] * count, [(190, 255, 20), (255, 200, 10)], 4, seed=9)


def _stained_glass(count: int) -> list[Rgb]:
    """Every light its own colour. Steps of the golden ratio keep neighbours as different as they can be."""
    return [_hsv(n * 0.61803, 1, 1) for n in range(count)]


def _sunset(count: int) -> list[Rgb]:
    stops = ((255, 180, 30), (255, 80, 0), (255, 20, 70), (120, 0, 140), (25, 0, 90))
    lights = []
    for n in range(count):
        at, share = divmod(n / max(1, count - 1) * (len(stops) - 1), 1)
        lights.append(_mix(stops[int(at)], stops[min(int(at) + 1, len(stops) - 1)], share))
    return lights


def _sakura(count: int) -> list[Rgb]:
    branch = _loop(count, (255, 60, 120), (255, 150, 180), (190, 20, 90))
    return _sparks(count, branch, [(255, 235, 225), (90, 255, 60)], 6, seed=2)


def _digital_rain(count: int) -> list[Rgb]:
    return _comets(count, [(0, 255, 60)] * max(1, round(count / 7)), base=(0, 10, 2), fade=0.5)


def _candy_cane(count: int) -> list[Rgb]:
    stripes = max(1, round(count / 6))
    return [(255, 0, 20) if (n / count * stripes) % 1 < 0.5 else _WHITE for n in range(count)]


def _toxic(count: int) -> list[Rgb]:
    return _strands(count, (120, 255, 0), (110, 0, 255), 4)


type _Paint = Callable[[int], list[Rgb]]
_PAINTED: dict[str, tuple[str, _Paint, str, int]] = {
    "Stained Glass": ("Every single light a different jewel colour, sparkling", _stained_glass, "twinkle", 35),
    "Prism": ("The whole spectrum at once, gliding along the strip", _prism, "forward", 50),
    "Nebula": ("Violet gas clouds with pinprick stars", _nebula, "twinkle", 30),
    "Aurora": ("Curtains of green, teal and violet", _aurora, "forward", 25),
    "Lava": ("Glowing cracks through dark rock", _lava, "forward", 20),
    "Deep Ocean": ("Blue swells with foam on the crests", _ocean, "backward", 30),
    "Comet Race": ("Three comets with fading tails chasing each other", _comet_race, "forward", 65),
    "Double Helix": ("Cyan and pink strands winding around each other", _double_helix, "forward", 45),
    "Cyberpunk": ("Hot pink, cyan and violet neon with dark gaps", _cyberpunk, "backward", 45),
    "Fireflies": ("A dark forest with lights blinking softly", _fireflies, "twinkle", 25),
    "Sunset": ("Gold through crimson into night, slowly breathing", _sunset, "breathe", 20),
    "Sakura": ("Cherry blossom with petals and fresh leaves", _sakura, "twinkle", 30),
    "Digital Rain": ("Green code streaming past", _digital_rain, "forward", 60),
    "Candy Cane": ("Red and white stripes on the move", _candy_cane, "forward", 35),
    "Toxic": ("Acid green oozing through purple", _toxic, "backward", 30),
}


# Layered patterns: the engine's own arrangements in new colours


def _recolored(layers: Sequence[LayeredLayerSpec], *palettes: tuple[Rgb, ...]) -> tuple[LayeredLayerSpec, ...]:
    return tuple(replace(layer, palette=palette) for layer, palette in zip(layers, palettes, strict=True))


def _meteor_storm(count: int) -> tuple[LayeredLayerSpec, ...]:
    ice, violet, gold = ((120, 200, 255), _WHITE), ((160, 60, 255), (255, 60, 200)), ((255, 190, 60), (255, 90, 0))
    return _recolored(shower_layers(count)[0], ice, violet, gold)


def _red_meteor_storm(count: int) -> tuple[LayeredLayerSpec, ...]:
    """Meteor Storm in shades of red: only the colours differ."""
    scarlet, crimson, ember = ((255, 0, 0), (255, 80, 60)), ((190, 0, 20), (255, 0, 45)), ((255, 40, 0), (140, 0, 0))
    return _recolored(_meteor_storm(count), scarlet, crimson, ember)


def _supernova(count: int) -> tuple[LayeredLayerSpec, ...]:
    _, _, outward = bloom_layers(count)
    hot, cold = ((255, 120, 0), (255, 220, 120)), ((120, 0, 255), (0, 120, 255))
    return _recolored(outward, hot, cold, ((255, 0, 90), (255, 200, 80)), ((0, 200, 255), (130, 0, 255)))


def _stacker(_count: int) -> tuple[LayeredLayerSpec, ...]:
    blocks = ((0, 240, 255), (255, 0, 140), (255, 200, 0), (90, 255, 0))
    return _recolored(stack_layers()[0], blocks, tuple(reversed(blocks)))


def _embers(count: int) -> tuple[LayeredLayerSpec, ...]:
    sky = next(preset for preset in rgbic_layers(count) if preset.preset_id == 502)
    return _recolored(sky.layers, ((255, 110, 0), (255, 190, 40)), ((160, 0, 0), (90, 0, 20)))


type _Stack = Callable[[int], tuple[LayeredLayerSpec, ...]]
_LAYERED: dict[str, tuple[str, _Stack]] = {
    "Meteor Storm": ("Ice, violet and gold meteors, each on its own path", _meteor_storm),
    "Red Meteor Storm": ("Scarlet, crimson and ember meteors, each on its own path", _red_meteor_storm),
    "Supernova": ("Colour bursting out over glittering dust", _supernova),
    "Stacker": ("Blocks that fly in and pile up", _stacker),
    "Embers": ("Coals that glow and die away at random", _embers),
}


def _movement(spec: LayeredMovementSpec) -> Movement:
    flags = pack(
        SharedValues.MovementFlags,
        0,
        enabled=spec.enabled,
        enter_exit_effect=spec.enter_exit,
        direction=spec.direction,
    )
    return Movement(flags, spec.distance, spec.speed)


def _wire(spec: LayeredLayerSpec) -> Layer:
    """A layer as the engine uploads it."""
    return Layer(
        applied_area=pack(
            SharedValues.AppliedArea, 0, width_tenths=spec.area.width_tenths, start_tenths=spec.area.start_tenths
        ),
        selection=spec.selection,
        layer_flags=pack(SharedValues.LayerFlags, 0, brightness_gradient=spec.brightness_gradient),
        brightness=tuple(
            (
                block.scope_high,
                block.scope_low,
                block.order,
                block.change_speed,
                block.brightest_retention,
                block.darkest_retention,
            )
            for block in spec.brightness_blocks
        ),
        distribution=pack(
            SharedValues.Distribution, 0, backwards=spec.distribution.backwards, method=spec.distribution.method
        ),
        colour_speed=spec.colour_speed,
        colour_retention=spec.colour_retention,
        palette=spec.palette,
        movements=(_movement(spec.selected_movement), _movement(spec.overall_movement)),
        priority=spec.priority,
        excess=spec.excess,
    )


# Endless random patterns


def _surprise(count: int, seed: int) -> Painting:
    """A pattern nobody has seen. The same number always gives the same one."""
    chance = random.Random(seed)
    first = chance.random()
    hues = [first + step for step in chance.choice([(0, 0.08, 0.16), (0, 0.5), (0, 1 / 3, 2 / 3), (0, 0.42, 0.58)])]
    colors = [_hsv(hue, chance.choice([1, 1, 0.8])) for hue in hues]
    match chance.choice(["flow", "comets", "bands", "sparks", "mosaic"]):
        case "flow":
            swell, shift = chance.randint(1, 4), chance.random()
            lights = [_hsv(hue, 1, 0.15 + 0.85 * _wave(n, count, swell, shift)) for n, hue in _hue_loop(count, hues)]
            motions = ["forward", "backward"]
        case "comets":
            heads = max(1, min(count // 4, chance.randint(1, 5)))
            dim = _mix(_BLACK, colors[-1], 0.05)
            lights = _comets(count, [colors[n % len(colors)] for n in range(heads)], dim, chance.uniform(0.4, 0.7))
            motions = ["forward"]
        case "bands":
            bands = len(colors) * chance.randint(1, 3)
            lights = [colors[int(n / count * bands) % len(colors)] for n in range(count)]
            motions = ["forward", "backward", "blend"]
        case "sparks":
            dark = [_mix(_BLACK, colors[0], 0.12)] * count
            lights = _sparks(count, dark, [*colors[1:], _WHITE], chance.randint(3, 6), chance.randrange(1000))
            motions = ["twinkle", "forward", "backward"]
        case _:
            lights = [_hsv(chance.choice(hues) + chance.uniform(-0.04, 0.04)) for _ in range(count)]
            motions = ["twinkle", "breathe", "blend"]
    return Painting(tuple(map(to_hex, lights)), chance.choice(motions), chance.randint(20, 55))


# What the light class uses


def painted(name: str, count: int) -> tuple[str, Painting] | None:
    """The painted pattern of this name, ignoring case, for a strip of `count` lights, and its proper name.
    "Surprise" makes a new one, whose name includes the number that brings it back."""
    if found := re.fullmatch(rf"{SURPRISE}(?:\s+(\d{{1,9}}))?", name.strip(), re.IGNORECASE):
        seed = int(found[1]) if found[1] else secrets.randbelow(100_000)
        return f"{SURPRISE} {seed}", _surprise(count, seed)
    for proper, (_description, paint, motion, speed) in _PAINTED.items():
        if proper.casefold() == name.strip().casefold():
            return proper, Painting(tuple(map(to_hex, paint(count))), motion, speed)
    return None


def layered(name: str, count: int) -> tuple[str, tuple[Layer, ...]] | None:
    for proper, (_description, stack) in _LAYERED.items():
        if proper.casefold() == name.strip().casefold():
            return proper, tuple(map(_wire, stack(count)))
    return None


def catalogue(count: int, *, layers: bool) -> tuple[Pattern, ...]:
    """Every named pattern, for a strip of `count` lights."""
    found = []
    for name, (description, paint, motion, speed) in _PAINTED.items():
        found.append(Pattern(name, description, tuple(map(to_hex, paint(count))), motion, speed))
    if layers:
        for name, (description, stack) in _LAYERED.items():
            palette = dict.fromkeys(to_hex(color) for layer in stack(count) for color in layer.palette)
            found.append(Pattern(name, description, tuple(palette), None, None))
    return tuple(found)
