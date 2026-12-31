"""Pictures that change many times a second, for games and animation."""

from __future__ import annotations

import asyncio
import time
from collections.abc import Sequence
from types import TracebackType
from typing import TYPE_CHECKING, Self

from ._engine.models.vocab import Capability
from .colors import Color, parse_color
from .errors import InvalidRequestError, LightError

if TYPE_CHECKING:
    from .light import Light, LightState

type _Rgb = tuple[int, int, int]

_REPEAT = 2.0  # seconds; an idle connection closes, and opening it again would hold up the next move
_RETRY = 0.5
_OVERDUE = 0.4  # seconds after which a colour goes first however dark it is, or constant movement could hold it up


class Canvas:
    """What each segment shows and what it should show, and so which colour to send next."""

    def __init__(self, count: int) -> None:
        self.wanted: list[_Rgb] | None = None
        self.shown: list[_Rgb | None] = [None] * count
        self._waiting = [0.0] * count  # since when each segment has not been as wanted

    def want(self, colors: Sequence[_Rgb]) -> None:
        now = time.monotonic()
        for at, color in enumerate(colors):
            if self.wanted is None or self.wanted[at] == self.shown[at] != color:  # it was right until now
                self._waiting[at] = now
        self.wanted = list(colors)

    def forget(self) -> None:
        """Something else may have drawn over it."""
        self.shown = [None] * len(self.shown)

    def next(self) -> _Rgb | None:
        """The colour to send now, if any segment waits for one."""
        if self.wanted is None:
            return None
        wanted = self.wanted
        waiting = [at for at, color in enumerate(wanted) if color != self.shown[at]]
        if not waiting:
            return None
        overdue = time.monotonic() - _OVERDUE
        late = [at for at in waiting if self._waiting[at] < overdue]
        if late:
            return wanted[min(late, key=lambda at: self._waiting[at])]
        return wanted[min(waiting, key=lambda at: (-sum(wanted[at]), self._waiting[at]))]

    def send(self, color: _Rgb) -> list[int]:
        """The numbers of the segments to give this colour, which count as showing it from now on."""
        assert self.wanted is not None
        # Every segment of this colour goes along, since a longer list takes no longer.
        places = [at for at, each in enumerate(self.wanted) if each == color]
        for at in places:
            self.shown[at] = color
        return [at + 1 for at in places]


class Live:
    """A colour for every segment, changed as fast as the light can follow. Get one from `Light.live()`.

    A light takes about ten colours a second. A change that needs several, such as a dot that moves (light the new
    place, darken the old one), arrives one colour at a time, the brightest first so that a moving dot never vanishes.
    Pictures are never queued. If they come too fast, the light skips to the newest.
    """

    def __init__(self, light: Light) -> None:
        self._light = light
        self._before: LightState | None = None
        self._canvas = Canvas(0)
        self._changes = 0  # what `Light._changes` was when the canvas was true
        self._news = asyncio.Event()
        self._closing = False
        self._task: asyncio.Task[None] | None = None
        self._error: LightError | None = None

    async def __aenter__(self) -> Self:
        await self.start()
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, traceback: TracebackType | None
    ) -> None:
        await self.stop()

    async def start(self) -> None:
        """Remember what the light shows, and get it ready."""
        light = self._light
        before = await light.refresh()
        if Capability.SEGMENT_RGB not in light.capabilities:
            raise InvalidRequestError("this light has no segments that take colours of their own")
        self._before = before
        try:
            if not before.on:
                await light.turn_on()
            if any(segment.brightness not in (None, 100) for segment in before.segments):
                await light.set_segments(range(1, light.segment_count + 1), brightness=100)
        except LightError:
            await self.stop()
            raise
        self._canvas = Canvas(light.segment_count)
        self._changes = light._changes
        self._task = asyncio.create_task(self._run())

    async def stop(self) -> bool:
        """Put the light back to how it was. See `Light.restore` for when that is not possible."""
        self._closing = True
        self._news.set()
        if self._task is not None:
            await self._task  # it finishes the colour that is on its way
            self._task = None
        before, self._before = self._before, None
        return before is None or await self._light.restore(before)

    def show(self, colors: Sequence[Color]) -> None:
        """One colour for each segment. Returns at once. Raises if the light could not be reached since the last call;
        it keeps trying meanwhile."""
        wanted = [parse_color(color) for color in colors]
        if len(wanted) != len(self._canvas.shown):
            raise InvalidRequestError(
                f"give {len(self._canvas.shown)} colours, one for each segment, not {len(wanted)}"
            )
        self._canvas.want(wanted)
        self._news.set()
        error, self._error = self._error, None
        if error is not None:
            raise error

    async def _run(self) -> None:
        repeated = 0
        pause = max(0.2, min(_REPEAT, self._light._known.link.idle_release * 0.6))
        while not self._closing:
            self._news.clear()
            if self._light._changes != self._changes:  # something else drew over it
                self._changes = self._light._changes
                self._canvas.forget()
            color = self._canvas.next()
            if color is None:
                try:
                    async with asyncio.timeout(pause):
                        await self._news.wait()
                    continue
                except TimeoutError:
                    if self._canvas.wanted is None:
                        continue
                # Say one of the colours again. That also mends whatever the light may have missed.
                colors = list(dict.fromkeys(self._canvas.wanted))
                repeated += 1
                color = colors[repeated % len(colors)]
            await self._send(color)

    async def _send(self, color: _Rgb) -> None:
        try:
            await self._light._send_live(self._canvas.send(color), color)
        except LightError as err:
            self._error = err
            self._canvas.forget()
            await asyncio.sleep(_RETRY)
