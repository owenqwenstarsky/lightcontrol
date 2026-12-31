"""One Govee light, controlled over Bluetooth."""

from __future__ import annotations

import asyncio
import difflib
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from contextlib import contextmanager
from dataclasses import dataclass, replace
from types import TracebackType
from typing import Any, Self

from bleak import BleakClient
from bleak.exc import BleakError
from bleak_retry_connector import BleakNotFoundError

from ._engine.models.product import Resolved
from ._engine.models.registry import MODELS
from ._engine.models.vocab import Capability, EffectKind
from ._engine.runtime import intents, status
from ._engine.runtime.commands import CompiledSubmission, DeviceCommandError, RejectedError
from ._engine.runtime.device import Device
from ._engine.runtime.identity import ProtocolConflictError
from ._engine.runtime.intents import Intent
from ._engine.runtime.status import Ack, is_static_mode
from .bluetooth import SCAN_TIMEOUT, FoundLight, check_model, find, open_connection
from .colors import Color, parse_color, to_hex
from .errors import CommandRejectedError, InvalidRequestError, LightConnectionError, LightError
from .live import Live
from .patterns import MOTIONS, SURPRISE, Painting, Pattern, catalogue, layered, painted

_PAINT_SLOT = 201  # which of the light's numbered places for people's own designs to use
_LIVE_REPLY = 1.0  # seconds; a light that is still there answers within a tenth of one


@dataclass(frozen=True)
class SegmentState:
    color: str | None  # "#rrggbb"
    kelvin: int | None
    brightness: int | None


@dataclass(frozen=True)
class LightState:
    """What the light last reported, updated by what it has since been told. None means unknown or not applicable."""

    on: bool | None
    brightness: int | None  # percent
    color: str | None  # "#rrggbb", when the whole light shows one colour
    kelvin: int | None  # when the whole light shows one white
    mode: str | None  # "static", "scene", "music", "video", "pattern", "painting" or another mode the light names
    effect: str | None  # the running scene, music mode, video mode or pattern
    painting: Painting | None  # what each light shows, for a painting or a painted pattern started from here
    segments: tuple[SegmentState, ...]  # empty unless the light has several and shows steady colours
    parts: Mapping[str, bool | None]  # separately switched parts, for lamps that have them
    confirmed: bool  # False while the light has yet to confirm something it was told


@dataclass(frozen=True)
class SceneSpeed:
    """The speeds a scene offers, as whole numbers from `low` to `high`."""

    low: int
    high: int
    default: int | None


@contextmanager
def _translated() -> Iterator[None]:
    """Raise this package's errors in place of the engine's."""
    try:
        yield
    except LightError:
        raise
    except RejectedError as err:
        raise CommandRejectedError(str(err)) from err
    except ProtocolConflictError as err:
        raise LightConnectionError(f"could not identify this version of the light: {err}") from err
    except (BleakError, TimeoutError, DeviceCommandError) as err:
        raise LightConnectionError(f"could not communicate with the light: {err or type(err).__name__}") from err
    except ValueError as err:
        raise InvalidRequestError(str(err)) from err


def _percent(name: str, value: int, low: int) -> int:
    if type(value) is not int or not low <= value <= 100:
        raise InvalidRequestError(f"{name} must be a whole number from {low} to 100")
    return value


def _choose(kind: str, wanted: str, choices: Mapping[str, str]) -> str:
    """The choice whose name matches, ignoring case and spacing."""
    key = " ".join(wanted.replace("_", " ").split()).casefold()
    named = {" ".join(name.replace("_", " ").split()).casefold(): value for name, value in choices.items()}
    if key in named:
        return named[key]
    if not named:
        raise InvalidRequestError(f"this light has no {kind}s")
    close = difflib.get_close_matches(key, named, n=3)
    hint = f"; did you mean {' or '.join(close)}?" if close else ""
    raise InvalidRequestError(f"this light has no {kind} called {wanted!r}{hint}")


class Light:
    """A light to control. It connects when first used, disconnects when idle, and reconnects by itself.

        async with Light("H6199") as light:
            await light.set_color("orange")

    `target` is an address, a Bluetooth name, a model or a result of `discover()`. Leave it out when there is only
    one light nearby. `model` is only needed when the light's name does not give it away. `idle_timeout` is how many
    seconds to keep an unused connection; while it is open, the Govee app cannot connect. None uses the model's own.

    Commands return True once the light confirms them, and False if it did not or a newer command replaced them.
    """

    def __init__(
        self,
        target: str | FoundLight | None = None,
        *,
        model: str | None = None,
        scan_timeout: float = SCAN_TIMEOUT,
        idle_timeout: float | None = None,
    ) -> None:
        self._found = target if isinstance(target, FoundLight) else None
        self._target = target.address if isinstance(target, FoundLight) else target
        self._model = check_model(model) if model is not None else None
        self._scan_timeout = scan_timeout
        self._idle_timeout = idle_timeout
        self._device: Device | None = None
        # The light only reports a number for these, so remember what was sent: the mode it reports, name and painting.
        self._sent: tuple[object, str | None, Painting | None] | None = None
        self._connecting = asyncio.Lock()
        self._changes = 0  # goes up whenever something other than brightness is sent

    async def __aenter__(self) -> Self:
        await self.connect()
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, traceback: TracebackType | None
    ) -> None:
        await self.close()

    # Connection

    async def connect(self) -> None:
        """Find the light, connect and read its state. Commands do this themselves when needed."""
        await self._ready()

    async def close(self) -> None:
        """Disconnect now, freeing the light for other apps. Using the light again reconnects."""
        device, self._device = self._device, None
        if device is not None:
            await device.shutdown()

    @property
    def connected(self) -> bool:
        return self._device is not None and self._device.link.connected

    async def _ready(self) -> Device:
        """A connected device whose state is known. Nothing may be sent before the light has said what it is."""
        async with self._connecting:
            with _translated():
                if self._found is None:
                    self._found = await find(self._target, model=self._model, timeout=self._scan_timeout)
                    self._target = self._found.address
                if (device := self._device) is None:
                    device = self._device = self._new_device(self._found)
                if not device.link.connected:
                    try:
                        await device.refresh(give_way=False)
                        if missing := device.identity.missing:
                            raise LightConnectionError(f"the light did not report its {' or '.join(missing)}")
                    except (ProtocolConflictError, LightConnectionError):
                        await self.close()
                        self._found = None  # a later advertisement may carry what this one lacked, so scan again
                        raise
                return device

    def _new_device(self, found: FoundLight) -> Device:
        sku = self._model or found.model
        if sku is None:
            raise InvalidRequestError(f"cannot tell the model from the name {found.name!r}; pass model=")
        device = Device(self._open, found.address, MODELS[check_model(sku)])
        device.advertisement(found.manufacturer_data, found.name)
        if self._idle_timeout is not None:
            device.link.idle_release = self._idle_timeout
        return device

    async def _open(self, on_lost: Callable[[BleakClient], None]) -> BleakClient:
        assert self._found is not None
        try:
            return await open_connection(self._found, on_lost)
        except BleakNotFoundError:  # the system has forgotten it since the last scan
            self._found = await find(self._found.address, model=self._model, timeout=self._scan_timeout)
            if self._device is not None:
                self._device.advertisement(self._found.manufacturer_data, self._found.name)
            return await open_connection(self._found, on_lost)

    # Commands

    async def set(
        self,
        *,
        on: bool | None = None,
        brightness: int | None = None,
        color: Color | None = None,
        kelvin: int | None = None,
        scene: str | None = None,
        scene_speed: int | None = None,
        music: str | None = None,
        sensitivity: int | None = None,
        video: str | None = None,
    ) -> bool:
        """Change several things at once. Anything but `on=False` also switches the light on if it is off."""
        changes = [each for each in (color, kelvin, scene, music, video) if each is not None]
        if len(changes) > 1:
            raise InvalidRequestError("choose only one of color, kelvin, scene, music and video")
        if scene_speed is not None and scene is None:
            raise InvalidRequestError("scene_speed needs a scene")
        if sensitivity is not None and music is None:
            raise InvalidRequestError("sensitivity needs a music mode")
        if on is None and brightness is None and not changes:
            raise InvalidRequestError("nothing to change")
        if on is False and (brightness is not None or changes):
            raise InvalidRequestError("on=False cannot be combined with other changes")
        rgb = parse_color(color) if color is not None else None
        level = _percent("brightness", brightness, 1) if brightness is not None else None
        if sensitivity is not None:
            _percent("sensitivity", sensitivity, 0)

        device = await self._ready()
        with _translated():
            model = device.identity.current
            wanted: list[Intent] = [] if on is None else [intents.Power(on)]
            if level is not None:
                wanted.append(intents.Brightness(level))
            if rgb is not None:
                wanted.append(intents.Colour(rgb))
            elif kelvin is not None:
                wanted.append(intents.ColourTemp(_kelvin(model, kelvin)))
            elif scene is not None:
                key = _choose("scene", scene, _scenes(model))
                assert model.scenes is not None
                if scene_speed is not None and not model.scenes.by_name[key].accepts_speed(scene_speed):
                    raise InvalidRequestError(f"scene {scene!r} does not offer speed {scene_speed}")
                wanted.append(intents.Scene(key, scene_speed))
            elif music is not None:
                wanted.append(intents.MusicIntent(_choose("music mode", music, _music(model)), sensitivity=sensitivity))
            elif video is not None:
                wanted.append(intents.VideoIntent(_choose("video mode", video, _video(model))))
            return await self._send(device, wanted, wake=on is None)

    async def turn_on(self) -> bool:
        return await self.set(on=True)

    async def turn_off(self) -> bool:
        return await self.set(on=False)

    async def toggle(self) -> bool:
        """Switch on if off, and off if on, going by what the light says now."""
        await self.refresh()
        return await self.set(on=not self.state.on)

    async def set_brightness(self, percent: int) -> bool:
        """From 1 to 100."""
        return await self.set(brightness=percent)

    async def set_color(self, color: Color) -> bool:
        """A hex string, a colour name or (red, green, blue)."""
        return await self.set(color=color)

    async def set_white(self, kelvin: int) -> bool:
        """A white from warm (low) to cool (high), within `kelvin_range`."""
        return await self.set(kelvin=kelvin)

    async def set_scene(self, name: str, *, speed: int | None = None) -> bool:
        """One of `scenes`. Speed is for the scenes in `scene_speeds`."""
        return await self.set(scene=name, scene_speed=speed)

    async def set_music(self, mode: str, *, sensitivity: int | None = None) -> bool:
        """One of `music_modes`: the light reacts to sound with its own microphone. Sensitivity is from 0 to 100."""
        return await self.set(music=mode, sensitivity=sensitivity)

    async def set_video(self, mode: str) -> bool:
        """One of `video_modes`: a TV backlight follows its camera."""
        return await self.set(video=mode)

    async def paint(self, colors: Sequence[Color], *, motion: str = "forward", speed: int = 50) -> bool:
        """Give every light along the strip its own colour; `light_count` is how many there are. Fewer colours repeat.
        `motion` is one of `motions`, and speed is from 0 to 100. The light then runs it by itself."""
        shades = [to_hex(parse_color(color)) for color in colors]
        if not shades:
            raise InvalidRequestError("give at least one colour")
        await self._ready()
        count = self._paintable()
        if len(shades) > count:
            raise InvalidRequestError(f"this light has {count} lights to paint, not {len(shades)}")
        repeated = tuple(shades[n % len(shades)] for n in range(count))
        return await self._start_painting(None, Painting(repeated, motion, speed))

    async def set_pattern(self, name: str, *, speed: int | None = None) -> bool:
        """One of `patterns`, or "Surprise" for a new random one. `state.effect` then has its name, such as
        "Surprise 4821", which brings the same one back."""
        await self._ready()
        count = self._paintable()
        if (found := painted(name, count)) is not None:
            proper, painting = found
            painting = replace(painting, motion=self._nearest(painting.motion))
            return await self._start_painting(proper, painting if speed is None else replace(painting, speed=speed))
        if self._layerable and (stack := layered(name, count)) is not None:
            if speed is not None:
                raise InvalidRequestError(f"the pattern {stack[0]!r} has no speed to choose")
            with _translated():
                route = self._resolved.effects[EffectKind.LAYERED]
                assert route.default_code is not None
                intent = intents.LayeredEffect(stack[1], route.default_code, reply=route.upload_reply)
                return await self._start_design(intent, stack[0], None)
        _choose("pattern", name, {each: each for each in (*(p.name for p in self.patterns), SURPRISE)})
        raise AssertionError("unreachable: a pattern in the list was not found")

    async def _start_painting(self, name: str | None, painting: Painting) -> bool:
        with _translated():
            return await self._start_design(self._painting_intent(painting), name, painting)

    def _painting_intent(self, painting: Painting) -> Intent:
        _percent("speed", painting.speed, 0)
        if painting.motion not in self.motions:
            raise InvalidRequestError(f"motion must be one of {', '.join(self.motions)}")
        model = self._resolved
        assert model.paint is not None
        style = next(each.code for each in model.paint.styles if each.key == MOTIONS[painting.motion])
        places = model.paint.wire_indices or range(len(painting.colors))
        groups: dict[str, list[int]] = {}
        for color, place in zip(painting.colors, places, strict=True):
            groups.setdefault(color, []).append(place)
        fills = tuple((parse_color(color), tuple(where)) for color, where in groups.items())
        return intents.PaintDiy(style, painting.speed, 100, (0, 0, 0), fills, _PAINT_SLOT)

    async def _start_design(self, intent: Intent, name: str | None, painting: Painting | None) -> bool:
        device = self._known
        if done := await self._send(device, [intent], wake=True):
            self._sent = (device.state.value("mode"), name, painting)
        return done

    async def set_segments(
        self,
        segments: Iterable[int],
        *,
        color: Color | None = None,
        kelvin: int | None = None,
        brightness: int | None = None,
    ) -> bool:
        """Change some segments of the light, numbered from 1 to `segment_count`."""
        chosen = tuple(dict.fromkeys(segments))
        if not chosen or any(type(segment) is not int or segment < 1 for segment in chosen):
            raise InvalidRequestError("segments must be a list of whole numbers from 1")
        if color is not None and kelvin is not None:
            raise InvalidRequestError("choose only one of color and kelvin")
        if color is None and kelvin is None and brightness is None:
            raise InvalidRequestError("nothing to change")
        rgb = parse_color(color) if color is not None else None
        level = _percent("brightness", brightness, 0) if brightness is not None else None

        device = await self._ready()
        with _translated():
            model = device.identity.current
            if max(chosen) > model.segments:
                raise InvalidRequestError(f"this light has segments 1 to {model.segments}")
            wanted: list[Intent] = []
            if rgb is not None:
                wanted.append(intents.SegmentColour(((chosen, rgb),)))
            elif kelvin is not None:
                wanted.append(intents.SegmentColourTemp(chosen, _kelvin(model, kelvin)))
            elif any(not set(chosen).isdisjoint(bar) for bar, _kelvin_now in device.state.white_bars()):
                raise InvalidRequestError("give these segments a colour before changing their brightness")
            if level is not None:
                wanted.append(intents.SegmentBrightness(chosen, level))
            return await self._send(device, wanted, wake=True, numbered=True)

    async def set_part(self, name: str, on: bool) -> bool:
        """Switch one of `parts` on or off, for a lamp made of separate lights."""
        device = await self._ready()
        with _translated():
            model = device.identity.current
            part = _choose("part", name, {part.key: part.key for part in model.parts})
            # Where parts are switched individually, switching the whole lamp on would light them all.
            wake = on and not model.status.part_status.individual
            return await self._send(device, [intents.PartPower(part, on)], wake=wake)

    async def _send(self, device: Device, wanted: list[Intent], *, wake: bool, numbered: bool = False) -> bool:
        """Send in order, after checking every request, so that a bad one sends nothing. `wake` first switches the
        light on if it is off."""
        if wake and (device.state.value("power") is not True or not device.state.field("power").confirmed):
            wanted.insert(0, intents.Power(True))
        for intent in wanted:
            device.check(intent)
        if any(not isinstance(intent, intents.Brightness) for intent in wanted):
            self._changes += 1
        model = device.identity.current
        # Segment numbers mean something else if the light turns out to be another version on reconnecting.
        submission = CompiledSubmission(model) if numbered and model.parts else None
        confirmed = [await device.submit(intent, submission=submission) for intent in wanted]
        return all(confirmed)

    def live(self) -> Live:
        """Show pictures that change many times a second, for games and animation. Afterwards the light goes back to
        how it was.

            async with light.live() as live:
                live.show(["red"] + ["#000"] * (light.segment_count - 1))
        """
        return Live(self)

    async def _send_live(self, segments: Sequence[int], rgb: tuple[int, int, int]) -> None:
        """Colour some segments, quickly."""
        await self._send_quickly(intents.SegmentColour(((tuple(segments), rgb),)))

    async def _send_quickly(self, intent: Intent) -> None:
        """Send something small, waiting for the light to say it heard, but without reading it back as `_send` does,
        which takes twice as long. `state` is only right again after a `refresh`."""
        device = await self._ready()
        with _translated():
            model, commands = device.identity.current, device.commands
            frames = intents.frames(model, intent)
            keys = tuple(status.reply_keys(model, frames))
            async with commands._lock, device.link.session():
                commands._full_refresh_requested = True  # its state is no longer what the engine thinks
                replies = await commands._exchange.send(frames, _LIVE_REPLY, keys=keys)
        for key, reply in zip(keys, replies, strict=True):
            if isinstance(reply, Ack) and not reply.ok:
                raise CommandRejectedError("the light refused a change")
            if key is not None and reply is None:
                raise LightConnectionError("the light did not answer")

    async def restore(self, before: LightState) -> bool:
        """Put the light back to an earlier `state`. False if that is not fully possible: the light does not say
        enough about some things, such as a design started from the Govee app."""
        done = True
        if before.mode == "pattern" and before.effect is not None:
            await self.set_pattern(before.effect, speed=before.painting.speed if before.painting else None)
        elif before.painting is not None:
            await self.paint(before.painting.colors, motion=before.painting.motion, speed=before.painting.speed)
        elif before.mode in ("scene", "music", "video") and before.effect is not None:
            await self.set(**{before.mode: before.effect})  # type: ignore[arg-type]
        elif before.color is not None:
            await self.set_color(before.color)
        elif before.kelvin is not None:
            await self.set_white(before.kelvin)
        elif before.segments:
            whites = _grouped(before.segments, "kelvin")
            if whites:  # the whole light first, as many cannot set the white of a segment
                await self.set_white(next(iter(whites)))
            for kelvin, numbers in list(whites.items())[1:]:
                await self.set_segments(numbers, kelvin=kelvin)
            for color, numbers in _grouped(before.segments, "color").items():
                await self.set_segments(numbers, color=color)
        else:
            done = False
        for level, numbers in _grouped(before.segments, "brightness").items():
            if level != 100:
                await self.set_segments(numbers, brightness=level)
        if before.brightness is not None and before.brightness != self.state.brightness:
            await self.set_brightness(before.brightness)
        if before.on is False:
            await self.turn_off()
        return done

    # What the light is, can do and is doing

    async def refresh(self) -> LightState:
        """Ask the light for its state."""
        connected = self.connected
        device = await self._ready()
        if connected:  # otherwise connecting has just read everything
            with _translated():
                await device.refresh(give_way=False)
        return self.state

    @property
    def found(self) -> FoundLight:
        if self._found is None:
            raise LightError("the light has not been found yet; call connect() first")
        return self._found

    @property
    def address(self) -> str:
        return self.found.address

    @property
    def name(self) -> str:
        return self.found.name

    @property
    def model(self) -> str:
        return self._known.model.sku

    @property
    def firmware(self) -> str | None:
        return self._known.identity.firmware

    @property
    def capabilities(self) -> frozenset[str]:
        """What this light can do, such as "rgb", "scene" or "segment_rgb"."""
        return frozenset(str(each) for each in self._resolved.capabilities)

    @property
    def kelvin_range(self) -> tuple[int, int] | None:
        model = self._resolved
        return model.commands.kelvin.display_bounds if Capability.COLOUR_TEMP in model.capabilities else None

    @property
    def segment_count(self) -> int:
        return self._resolved.segments

    @property
    def parts(self) -> tuple[str, ...]:
        return tuple(part.key for part in self._resolved.parts)

    @property
    def scenes(self) -> tuple[str, ...]:
        return tuple(sorted(_scenes(self._resolved), key=str.casefold))

    @property
    def light_count(self) -> int:
        """How many lights can each be painted a colour of their own, or 0. There can be more than segments."""
        model = self._resolved
        return (model.paint_count or 0) if model.paint is not None and EffectKind.PAINTED in model.effects else 0

    @property
    def motions(self) -> tuple[str, ...]:
        """What painted lights can do."""
        if not self.light_count:
            return ()
        assert self._resolved.paint is not None
        offered = {style.key for style in self._resolved.paint.styles}
        return tuple(motion for motion, key in MOTIONS.items() if key in offered)

    @property
    def patterns(self) -> tuple[Pattern, ...]:
        """Ready-made patterns for `set_pattern`."""
        if not self.light_count:
            return ()
        found = catalogue(self.light_count, layers=self._layerable)
        return tuple(replace(each, motion=self._nearest(each.motion)) if each.motion else each for each in found)

    def _nearest(self, motion: str) -> str:
        """The motion a pattern asks for, or a calm one on lamps that lack it."""
        return motion if motion in self.motions else "breathe" if "breathe" in self.motions else self.motions[0]

    @property
    def _layerable(self) -> bool:
        route = self._resolved.effects.get(EffectKind.LAYERED)
        return route is not None and route.default_code is not None and self._resolved.lights is not None

    def _paintable(self) -> int:
        if not (count := self.light_count):
            raise InvalidRequestError("this light cannot be painted; its segments may take colours")
        return count

    @property
    def scene_speeds(self) -> dict[str, SceneSpeed]:
        """The scenes whose speed can be chosen."""
        speeds = {}
        for label, key in _scenes(self._resolved).items():
            scene = self._resolved.scenes.by_name[key]  # type: ignore[union-attr]
            low, high = scene.speed_range or (0, scene.speed_options - 1)
            if high > low:
                speeds[label] = SceneSpeed(low, high, scene.speed_default)
        return speeds

    @property
    def music_modes(self) -> tuple[str, ...]:
        return tuple(_music(self._resolved))

    @property
    def video_modes(self) -> tuple[str, ...]:
        return tuple(_video(self._resolved))

    @property
    def state(self) -> LightState:
        """The last known state, without asking the light again."""
        state, model = self._known.state, self._resolved
        mode = state.value("mode")
        mode = mode if isinstance(mode, tuple) else None
        steady = mode is None or is_static_mode(mode)
        level = state.value("brightness") if Capability.BRIGHTNESS in model.capabilities else None
        shown = [self._shown(state.value(("colour", n))) for n in range(1, model.segments + 1)] if steady else []
        color, kelvin = shown[0] if shown and shown.count(shown[0]) == len(shown) else (None, None)
        levels = [state.value(("level", n)) for n in range(1, len(shown) + 1)]
        power = state.value("power")
        design = self._sent if self._sent is not None and self._sent[0] == mode is not None else None
        name = None if mode is None else "static" if steady else str(mode[0])
        if design is not None:
            name = "pattern" if design[1] is not None else "painting"
        return LightState(
            on=power if isinstance(power, bool) else None,
            brightness=level if isinstance(level, int) else None,
            color=color,
            kelvin=kelvin,
            mode=name,
            effect=design[1] if design is not None else None if steady else self._effect(mode),
            painting=design[2] if design is not None else None,
            segments=tuple(
                SegmentState(*each, value if isinstance(value, int) else None)
                for each, value in zip(shown, levels, strict=True)
            )
            if len(shown) > 1
            else (),
            parts={
                part.key: value if isinstance(value := state.value(("part", part.enable)), bool) else None
                for part in model.parts
            },
            confirmed=all(each.confirmed for each in state.fields.values()),
        )

    def _shown(self, value: object) -> tuple[str | None, int | None]:
        """A reported colour as (hex, kelvin)."""
        if isinstance(value, tuple):
            return to_hex(value), None  # type: ignore[arg-type]
        if type(value) is int:
            return None, self._resolved.status.reported_kelvin.to_display(value)
        return None, None

    def _effect(self, mode: tuple[str, int | None] | None) -> str | None:
        model = self._resolved
        running = intents.resumed(model, mode, self._known.state.reported)  # type: ignore[arg-type]
        if isinstance(running, intents.Scene) and model.scenes is not None:
            return model.scenes.by_name[running.key].label
        return getattr(running, "mode", None)

    @property
    def _known(self) -> Device:
        if self._device is None:
            raise LightError("the light is not connected; call connect() first")
        return self._device

    @property
    def _resolved(self) -> Resolved:
        return self._known.identity.current


def _grouped(segments: Sequence[SegmentState], name: str) -> dict[Any, list[int]]:
    """The numbers of the segments that have each value."""
    groups: dict[Any, list[int]] = {}
    for number, segment in enumerate(segments, start=1):
        if (value := getattr(segment, name)) is not None:
            groups.setdefault(value, []).append(number)
    return groups


def _kelvin(model: Resolved, kelvin: int) -> int:
    scale = model.commands.kelvin
    low, high = scale.display_bounds
    if type(kelvin) is not int or not low <= kelvin <= high:
        raise InvalidRequestError(f"kelvin must be a whole number from {low} to {high}")
    return scale.from_display(kelvin)


def _scenes(model: Resolved) -> dict[str, str]:
    if model.scenes is None:
        return {}
    return {scene.label: key for key, scene in model.scenes.by_name.items() if model.scenes.accepts(scene)}


def _music(model: Resolved) -> dict[str, str]:
    return {mode.slug: mode.slug for mode in model.music.modes} if model.music is not None else {}


def _video(model: Resolved) -> dict[str, str]:
    return {mode.slug: mode.slug for mode in model.video.modes} if model.video is not None else {}
