"""Timed shows: which colours, effects and brightness lights have at each moment of a song.

A `Show` is what the editor saves, beside its song. A `Score` is one light's part of it, worked out as the looks it goes
through, one after another. Times are whole milliseconds from the start of the song.
"""

from __future__ import annotations

import math
import os
from bisect import bisect_right
from collections import deque
from collections.abc import Iterable, Iterator, Sequence
from contextlib import suppress
from dataclasses import dataclass
from itertools import pairwise
from pathlib import Path
from typing import Annotated, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator

from .colors import Rgb, parse_color
from .errors import InvalidRequestError, LightError
from .patterns import MOTIONS

SUFFIX = ".show.json"
FADE_STEP = 100  # about as often as a light takes a command, so finer steps would only be skipped
COMMAND = 100  # how long a light usually takes over a command
EARLY = 300  # how long before its moment a change that needs many commands may begin
_LATE = 250  # a change that is complete later than this looks out of time
_EFFECT_COST = 3  # commands that starting an effect takes about as long as

_FLASHES = 3  # more than this many in a second can trigger seizures in people with photosensitive epilepsy
_SECOND = 990  # a little less, so that exactly three a second is allowed however times were rounded
_FLASH = 0.2  # how much brighter, as a part of full brightness, counts as a flash

type Span = tuple[int, int]

_Time = Annotated[int, Field(ge=0, le=24 * 60 * 60 * 1000)]
_Percent = Annotated[int, Field(ge=1, le=100)]
_Speed = Annotated[int, Field(ge=0, le=100)]
_Hex = Annotated[str, Field(pattern=r"^#[0-9a-f]{6}$")]


class StaleShowError(LightError):
    """The show was changed elsewhere since it was loaded. Nothing was saved."""


# What is saved


class _Part(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Effect(_Part):
    """Something the light does by itself, which takes all of it."""

    start: _Time
    end: _Time
    kind: Literal["scene", "pattern", "painting", "white"]
    name: str | None = Field(None, max_length=200)  # of a scene or pattern
    speed: _Speed | None = None
    colors: list[_Hex] | None = Field(None, min_length=1, max_length=1000)  # of a painting, one for each light
    motion: str | None = None
    kelvin: int | None = Field(None, ge=1000, le=20000)

    @model_validator(mode="after")
    def _complete(self) -> Self:
        if self.kind in ("scene", "pattern") and not self.name:
            raise ValueError(f"a {self.kind} needs a name")
        if self.kind == "white" and self.kelvin is None:
            raise ValueError("a white needs its kelvin")
        if self.kind == "painting" and (self.colors is None or self.motion not in MOTIONS or self.speed is None):
            raise ValueError("a painting needs colours, a motion and a speed")
        return self


class Track(_Part):
    """What one light does."""

    light: str = Field(min_length=1, max_length=100)  # its address
    name: str = Field(max_length=200)
    model: str = Field(max_length=50)
    segments: int = Field(ge=1, le=255)
    delay: int = Field(0, ge=-2000, le=2000)  # to show it this much later, or earlier if negative
    background: _Hex = "#000000"  # where nothing is painted
    # For each segment, what is painted: start, end, colour, and the colour it fades to by the end, if it does
    rows: list[Annotated[list[tuple[_Time, _Time, _Hex, _Hex | None]], Field(max_length=100_000)]]
    effects: list[Effect] = Field(default_factory=list, max_length=10_000)
    brightness: list[tuple[_Time, _Percent]] = Field(default_factory=list, max_length=100_000)  # joined by lines

    @model_validator(mode="after")
    def _in_order(self) -> Self:
        if len(self.rows) != self.segments:
            raise ValueError(f"there must be {self.segments} rows, one for each segment, not {len(self.rows)}")
        for row in self.rows:
            _check_order((start, end) for start, end, _color, _to in row)
        _check_order((effect.start, effect.end) for effect in self.effects)
        if any(a[0] >= b[0] for a, b in pairwise(self.brightness)):
            raise ValueError("brightness points must be in order, one for each time")
        return self


class Grid(_Part):
    """How the editor lays lines over the beats. It has no effect on playing."""

    shift: int = Field(0, ge=-60_000, le=60_000)
    bar: int = Field(0, ge=0, le=3)  # which beat bars start on
    bpm: float | None = Field(None, ge=20, le=400)  # in place of the beats that were found


class Show(_Part):
    version: Literal[1] = 1
    revision: int = Field(0, ge=0)  # goes up each time it is saved
    grid: Grid = Field(default_factory=Grid)
    tracks: list[Track] = Field(default_factory=list, max_length=16)

    @model_validator(mode="after")
    def _one_track_each(self) -> Self:
        if len({track.light for track in self.tracks}) != len(self.tracks):
            raise ValueError("each light can have only one track")
        return self


def _check_order(spans: Iterable[Span]) -> None:
    last = 0
    for start, end in spans:
        if not last <= start < end:
            raise ValueError("what is painted must be in order, without overlaps")
        last = end


class ShowStore:
    """The shows saved beside songs, such as "Party/song.mp3.show.json"."""

    def __init__(self, folder: Path) -> None:
        self._folder = folder

    def _path(self, song: str) -> Path:
        return self._folder / (song + SUFFIX)

    def has(self, song: str) -> bool:
        return self._path(song).is_file()

    def load(self, song: str) -> Show:
        """The song's show, or an empty one."""
        path = self._path(song)
        try:
            return Show.model_validate_json(path.read_bytes())
        except FileNotFoundError:
            return Show()
        except OSError as err:
            raise InvalidRequestError(f"cannot read {path.name}: {err}") from err
        except ValidationError as err:
            reason = err.errors()[0]["msg"]
            raise InvalidRequestError(f"{path.name} is damaged, or from a newer version: {reason}") from err

    def save(self, song: str, show: Show) -> Show:
        """Save a show whose revision is the one it was changed from. Returns it with its new revision."""
        self._check(song, show.revision)
        saved = show.model_copy(update={"revision": show.revision + 1})
        path = self._path(song)
        partial = path.with_name(f".{path.name}.partial")  # so that a crash cannot leave half a show
        try:
            partial.write_text(saved.model_dump_json())
            os.replace(partial, path)
        except OSError as err:
            with suppress(OSError):
                partial.unlink(missing_ok=True)
            raise InvalidRequestError(f"cannot save {path.name}: {err}") from err
        return saved

    def delete(self, song: str, revision: int) -> None:
        self._check(song, revision)
        try:
            self._path(song).unlink(missing_ok=True)
        except OSError as err:
            raise InvalidRequestError(f"cannot delete the show: {err}") from err

    def _check(self, song: str, revision: int) -> None:
        if self.load(song).revision != revision:
            raise StaleShowError("this show was changed somewhere else, such as in another tab")


# What a light does, look by look


@dataclass(frozen=True)
class Look:
    """What a light shows until the next one."""

    effect: Effect | None
    colors: tuple[Rgb, ...]  # one for each segment, or empty during an effect
    level: int  # of brightness, in percent


@dataclass(frozen=True)
class Score:
    """The looks of one light. The first lasts from before the song starts, and the last until after it ends."""

    times: tuple[int, ...]
    looks: tuple[Look, ...]
    sudden: tuple[bool, ...]  # False for a step of a fade, which nobody misses if it is skipped

    def at(self, time: float) -> Look:
        return self.looks[max(0, bisect_right(self.times, time) - 1)]

    def next(self, time: float) -> int | None:
        """When the look after the one at this time starts."""
        at = max(1, bisect_right(self.times, time))
        return self.times[at] if at < len(self.times) else None


def mix(one: Rgb, other: Rgb, share: float) -> Rgb:
    red, green, blue = (round(a + (b - a) * share) for a, b in zip(one, other, strict=True))
    return red, green, blue


def compose(track: Track, segments: int | None = None) -> Score:
    """Work out a track's looks, stretched to a light with this many segments."""
    count = segments or track.segments
    background = parse_color(track.background)
    changes: list[tuple[int, bool, int | str, object]] = []  # time, whether sudden, what changes, and to what
    for n in range(count):
        row = track.rows[int((n + 0.5) * track.segments / count)]
        changes += ((time, sudden, n, color) for time, sudden, color in _row_changes(row, background))
    for at, effect in enumerate(track.effects):
        changes.append((effect.start, True, "effect", effect))
        if at + 1 == len(track.effects) or track.effects[at + 1].start != effect.end:
            changes.append((effect.end, True, "effect", None))
    level = track.brightness[0][1] if track.brightness else 100
    changes += ((time, sudden, "level", level) for time, sudden, level in _level_changes(track.brightness))
    changes.sort(key=lambda change: change[0])

    colors, effect = [background] * count, None
    times, looks, suddens = [0], [Look(None, tuple(colors), level)], [True]
    at = 0
    while at < len(changes):
        time, any_sudden = changes[at][0], False
        while at < len(changes) and changes[at][0] == time:
            _, sudden, what, value = changes[at]
            any_sudden |= sudden
            if what == "effect":
                effect = value
            elif what == "level":
                level = value
            else:
                colors[what] = value  # type: ignore[index,call-overload]
            at += 1
        look = Look(effect, () if effect else tuple(colors), level)  # type: ignore[arg-type]
        if time == 0:
            looks[0] = look
        elif look != looks[-1]:
            times.append(time)
            looks.append(look)
            suddens.append(any_sudden)
    return Score(tuple(times), tuple(looks), tuple(suddens))


def _row_changes(row: Sequence[tuple[int, int, str, str | None]], background: Rgb) -> Iterator[tuple[int, bool, Rgb]]:
    for at, (start, end, shade, to) in enumerate(row):
        color = parse_color(shade)
        if to is None:
            yield start, True, color
        else:
            last, steps = parse_color(to), max(2, round((end - start) / FADE_STEP))
            for step in range(steps):
                yield start + (end - start) * step // steps, step == 0, mix(color, last, step / (steps - 1))
        if at + 1 == len(row) or row[at + 1][0] != end:
            yield end, True, background


def _level_changes(points: Sequence[tuple[int, int]]) -> Iterator[tuple[int, bool, int]]:
    for (start, one), (end, other) in pairwise(points):
        steps = min(max(1, round((end - start) / FADE_STEP)), abs(other - one))
        for step in range(1, steps + 1):
            sudden = steps == 1 and end - start < FADE_STEP
            yield start + (end - start) * step // steps, sudden, round(one + (other - one) * step / steps)


# What to warn about


def cost(before: Look, look: Look) -> int:
    """About how many commands it takes to get from one look to another."""
    level = int(before.level != look.level)
    if look.effect is not None:
        return level + (_EFFECT_COST if look.effect != before.effect else 0)
    if before.effect is not None or len(before.colors) != len(look.colors):
        return level + len(set(look.colors))
    return level + len({new for old, new in zip(before.colors, look.colors, strict=True) if old != new})


def too_fast(score: Score) -> list[Span]:
    """Where a light cannot keep up, and will leave things out."""
    found: list[Span] = []
    free = -math.inf  # when the light is done with everything before
    for at in range(1, len(score.times)):
        time, commands = score.times[at], cost(score.looks[at - 1], score.looks[at])
        following = score.times[at + 1] if at + 1 < len(score.times) else math.inf
        if not score.sudden[at]:
            if commands * COMMAND > EARLY:  # a fade this rough does not look like one
                found.append((time, int(min(time + commands * COMMAND, following))))
            continue
        sudden_next = next((score.times[n] for n in range(at + 1, len(score.times)) if score.sudden[n]), math.inf)
        begin = max(free, time - min(EARLY, (commands - 1) * COMMAND / 2) - COMMAND / 2)
        complete = begin + (commands - 0.5) * COMMAND
        if complete - time > _LATE or complete >= sudden_next:
            found.append((time, max(time + 1, int(min(complete, sudden_next)))))
        if begin + COMMAND / 2 < sudden_next:  # or else it skips this change altogether
            # By the next one it leaves the rest, but the command that is on its way still has to arrive.
            free = max(begin + COMMAND, min(begin + commands * COMMAND, sudden_next))
    return _joined(found)


class _Signal:
    """One colour channel of one place, and when it last flashed."""

    __slots__ = ("extreme", "rises", "up")

    def __init__(self, value: float) -> None:
        self.up = False
        self.extreme = value
        self.rises: deque[int] = deque(maxlen=_FLASHES)

    def allowed(self, value: float) -> float:
        """The earliest time it may change to this value."""
        if self.up or value - self.extreme < _FLASH or len(self.rises) < _FLASHES:
            return -math.inf
        return self.rises[0] + _SECOND

    def change(self, time: int, value: float) -> None:
        if self.up:
            if self.extreme - value >= _FLASH:
                self.up, self.extreme = False, value
            else:
                self.extreme = max(self.extreme, value)
        elif value - self.extreme >= _FLASH:
            self.up, self.extreme = True, value
            self.rises.append(time)
        else:
            self.extreme = min(self.extreme, value)


def _signals(look: Look, count: int) -> list[float]:
    """How bright each colour channel of each segment is, and of all of them together. What an effect shows by itself is
    not known, so it counts as white."""
    level = look.level / 100
    if look.effect is not None:
        return [level] * (3 * (count + 1))
    channels = [channel / 255 * level for color in look.colors for channel in color]
    return channels + [sum(channels[channel::3]) / count for channel in range(3)]


def limit_flashes(score: Score) -> tuple[Score, list[Span]]:
    """Hold back changes that would flash more than three times in a second: until they may, or altogether if something
    else comes first. Also returns where that was needed."""
    count = max(len(look.colors) for look in score.looks) or 1
    before = _signals(score.looks[0], count)
    signals = [_Signal(value) for value in before]
    times, looks, suddens = [score.times[0]], [score.looks[0]], [score.sudden[0]]
    found: list[Span] = []
    for at in range(1, len(score.times)):
        time, look = score.times[at], score.looks[at]
        following = score.times[at + 1] if at + 1 < len(score.times) else math.inf
        values = _signals(look, count)
        changed = [n for n, value in enumerate(values) if value != before[n]]
        allowed = max((signals[n].allowed(values[n]) for n in changed), default=-math.inf)
        if allowed > time:
            found.append((time, int(min(allowed, following))))
            if allowed >= following:
                continue
            time = int(allowed)
        for n in changed:
            signals[n].change(time, values[n])
        before = values
        if look != looks[-1]:
            times.append(time)
            looks.append(look)
            suddens.append(score.sudden[at])
    return Score(tuple(times), tuple(looks), tuple(suddens)), _joined(found)


def _joined(spans: Iterable[Span], gap: int = 500) -> list[Span]:
    """Spans close together, as one."""
    joined: list[Span] = []
    for start, end in spans:
        if joined and start - joined[-1][1] <= gap:
            joined[-1] = (joined[-1][0], max(end, joined[-1][1]))
        else:
            joined.append((start, end))
    return joined


class Warnings(BaseModel):
    """Parts of one track, as start and end."""

    fast: list[Span]  # where the light cannot keep up
    flashes: list[Span]  # where it would flash more than three times a second


def warnings(show: Show) -> list[Warnings]:
    """For each track, what may not turn out as painted."""
    scores = [compose(track) for track in show.tracks]
    return [Warnings(fast=too_fast(score), flashes=limit_flashes(score)[1]) for score in scores]
