"""Perform a timed show: several lights, each following its own track, in time with a song that plays elsewhere."""

from __future__ import annotations

import asyncio
import math
import statistics
import time
from collections import Counter, deque
from collections.abc import Awaitable, Callable
from contextlib import suppress
from dataclasses import dataclass

from ._engine.models.vocab import Capability
from ._engine.runtime import intents
from .colors import Rgb
from .errors import InvalidRequestError, LightConnectionError, LightError
from .light import Light, LightState
from .live import Canvas
from .show import COMMAND, EARLY, Effect, Look, Score, Show, Track, compose, cost, limit_flashes

_JUMP = 150  # milliseconds; a song this far from where it should be was moved, rather than measured inexactly
_EFFECT_LEAD = 300  # an effect takes about this long to start
_KEEP_ALIVE = 2.0  # seconds; an idle connection closes, and opening it again would hold up the next change
_RETRY = 0.5


class Clock:
    """Where the song is, in milliseconds, also between the times that somebody says so."""

    def __init__(self) -> None:
        self.playing = False
        self.jumps = 0  # goes up whenever it did not simply go on
        self._position = 0.0
        self._since = time.monotonic()

    @property
    def position(self) -> float:
        return self._position + ((time.monotonic() - self._since) * 1000 if self.playing else 0)

    def set(self, position: float, playing: bool) -> None:
        if playing != self.playing or abs(position - self.position) > _JUMP:
            self.jumps += 1
        self._position, self._since, self.playing = position, time.monotonic(), playing


@dataclass(frozen=True)
class _Send:
    """The next thing to tell the light: one of these."""

    effect: Effect | None = None
    color: Rgb | None = None
    level: int | None = None


class _Player:
    """Keeps one light at what its score says."""

    def __init__(self, light: Light, clock: Clock) -> None:
        self._light, self._clock = light, clock
        self._score: Score | None = None
        self._delay = 0
        self._before: LightState | None = None
        self._news = asyncio.Event()
        self._closing = False
        self._task: asyncio.Task[None] | None = None
        self.problem: str | None = None

        self._aim = -math.inf  # the moment in the song that the light is being made to show
        self._jumps = -1  # what the clock's were when that was true
        self._trips = deque([float(COMMAND)], maxlen=15)  # milliseconds that commands took
        self._changes = 0  # what `Light._changes` was when the rest was true
        self._canvas = Canvas(1)
        self._effect: Effect | None = None
        self._level: int | None = None
        self._level_last = False  # whether brightness was the last thing sent, as it takes turns with colours

    # Starting and stopping

    async def start(self, track: Track, *, limited: bool) -> None:
        """Remember what the light shows, and get it ready."""
        light = self._light
        before = await light.refresh()
        self._colors = Capability.RGB in light.capabilities
        self._levels = Capability.BRIGHTNESS in light.capabilities
        self._segments = light.segment_count if Capability.SEGMENT_RGB in light.capabilities else 1
        await self.follow(track, limited=limited)
        self._before = before
        try:
            if not before.on:
                await light.turn_on()
            if any(segment.brightness not in (None, 100) for segment in before.segments):
                await light.set_segments(range(1, light.segment_count + 1), brightness=100)
        except LightError:
            await self.stop()
            raise
        self._canvas = Canvas(self._segments)
        self._changes = light._changes
        self._task = asyncio.create_task(self._run())

    async def follow(self, track: Track, *, limited: bool) -> None:
        """Go by this track from now on."""
        score = await asyncio.to_thread(compose, track, self._segments)
        if limited:
            score, _ = await asyncio.to_thread(limit_flashes, score)
        self._score, self._delay = score, track.delay
        self._aim = -math.inf
        self.wake()

    def wake(self) -> None:
        """The clock was set."""
        self._news.set()

    async def stop(self) -> None:
        """Put the light back to how it was."""
        self._closing = True
        self._news.set()
        if self._task is not None:
            await asyncio.wait((self._task,))  # it finishes what is on its way
        before, self._before = self._before, None
        if before is None:
            return
        try:
            await self._restore(before)
        except LightConnectionError:  # worth another try, as nobody else will do it
            await self._restore(before)

    async def _restore(self, before: LightState) -> None:
        await self._light.refresh()  # as quick changes leave `state` behind, and restoring goes by it
        await self._light.restore(before)

    # Deciding what to send

    def _next(self) -> tuple[_Send | None, float]:
        """What to send now. If nothing, for how many seconds there will be nothing."""
        assert self._score is not None
        position = self._clock.position - self._delay
        if not self._clock.playing:
            self._jumps = -1
            return self._towards(self._score.at(position)), math.inf
        # The light changes about halfway through a command, the rest being its reply. So think ahead by that much:
        # `shows` is where the song will be when something sent at this moment is seen.
        trip = statistics.median(self._trips)
        shows = position + trip / 2
        if self._jumps != self._clock.jumps:
            self._jumps, self._aim = self._clock.jumps, -math.inf
        self._aim = max(self._aim, shows)
        look = self._score.at(self._aim)
        if (send := self._towards(look)) is not None:
            return send, 0
        if (following := self._score.next(self._aim)) is None:
            return None, math.inf
        coming = self._score.at(following)
        if coming.effect is not None and coming.effect != look.effect:
            lead = _EFFECT_LEAD - trip / 2
        else:  # half of the commands before the moment, and half after
            lead = min(EARLY, (cost(look, coming) - 1) * trip / 2)
        if (wait := following - lead - shows) > 0:
            return None, wait / 1000
        self._aim = following
        return self._towards(coming), 0

    def _towards(self, look: Look) -> _Send | None:
        """The next step to this look from what the light shows."""
        if look.effect is not None and look.effect != self._effect:
            return _Send(effect=look.effect)
        level = look.level if self._levels and look.level != self._level else None
        color = None
        if look.effect is None and self._colors:
            if self._effect is not None:
                self._canvas.forget()  # the effect drew over it
                self._effect = None
            self._canvas.want(look.colors)
            color = self._canvas.next()
            if color is not None and not any(self._canvas.shown):  # cover as much as possible first
                color = Counter(look.colors).most_common(1)[0][0]
        if level is not None and (color is None or not self._level_last):
            return _Send(level=level)
        return None if color is None else _Send(color=color)

    # Sending it

    async def _run(self) -> None:
        sent = time.monotonic()
        idle = max(0.2, min(_KEEP_ALIVE, self._light._known.link.idle_release * 0.6))
        while not self._closing:
            self._news.clear()
            if self._light._changes != self._changes:  # something else drew over it
                self._forget()
            send, wait = self._next()
            if send is None:
                left = sent + idle - time.monotonic()
                if left > 0:
                    with suppress(TimeoutError):
                        async with asyncio.timeout(min(wait, left)):
                            await self._news.wait()
                    continue
                send = self._again()
            sent = time.monotonic()
            await self._send(send)

    def _again(self) -> _Send:
        """Something the light already shows, to keep it connected. That also mends whatever it may have missed."""
        if self._level is not None:
            return _Send(level=self._level)
        wanted = self._canvas.wanted
        return _Send(color=wanted[0] if wanted and self._effect is None else None)

    def _forget(self) -> None:
        self._changes = self._light._changes
        self._canvas.forget()
        self._effect = self._level = None

    async def _send(self, send: _Send) -> None:
        light, started = self._light, time.monotonic()
        try:
            if send.effect is not None:
                self._effect = send.effect
                await self._start_effect(send.effect)
                self._changes = light._changes
            elif send.level is not None:
                self._level, self._level_last = send.level, True
                await light._send_quickly(intents.Brightness(send.level))
            elif send.color is not None:
                self._level_last = False
                places = self._canvas.send(send.color)
                if self._segments > 1:
                    await light._send_live(places, send.color)
                else:
                    await light._send_quickly(intents.Colour(send.color))
            else:
                await light.refresh()
        except InvalidRequestError as err:  # trying again would not help, so go on with the rest
            self.problem = str(err)
            self._changes = light._changes
        except LightError as err:
            self.problem = str(err)
            self._forget()
            await asyncio.sleep(_RETRY)
        else:
            if send.effect is None:
                self._trips.append((time.monotonic() - started) * 1000)
                if self.problem is not None and self._effect is None:
                    self.problem = None

    async def _start_effect(self, effect: Effect) -> None:
        light = self._light
        if effect.kind == "scene":
            await light.set(scene=effect.name, scene_speed=effect.speed)
        elif effect.kind == "pattern":
            assert effect.name is not None
            await light.set_pattern(effect.name, speed=effect.speed)
        elif effect.kind == "white":
            low, high = light.kelvin_range or (0, 0)
            await light.set(kelvin=min(high, max(low, effect.kelvin or 0)))
        else:
            assert effect.colors is not None and effect.motion is not None and effect.speed is not None
            colors, count = effect.colors, light.light_count
            if 0 < count < len(colors):  # painted for a longer light
                colors = [colors[n * len(colors) // count] for n in range(count)]
            await light.paint(colors, motion=effect.motion, speed=effect.speed)


class Performance:
    """A show on its lights. `find` gets a light by its address."""

    def __init__(self, show: Show, find: Callable[[str], Awaitable[Light]], *, limited: bool = True) -> None:
        self.clock = Clock()
        self._show, self._find, self._limited = show, find, limited
        self._names: dict[str, str] = {}
        self._players: dict[str, _Player] = {}
        self._failed: dict[str, str] = {}
        self._changing = asyncio.Lock()

    @property
    def lights(self) -> frozenset[str]:
        """The addresses of the lights it uses."""
        return frozenset(self._players)

    @property
    def status(self) -> dict[str, str | None]:
        """What is wrong with each light, by address, or None if it is ready. Those not there yet are left out."""
        return {**self._failed, **{address: player.problem for address, player in self._players.items()}}

    @property
    def problems(self) -> list[str]:
        return [f"{self._names[address]}: {problem}" for address, problem in self.status.items() if problem]

    async def start(self) -> None:
        """Get the lights ready, and show how the song begins. Lights that cannot be reached are left out."""
        async with self._changing:
            await self._update()

    async def update(self, show: Show, *, limited: bool) -> None:
        """Go by a changed show from now on, whichever lights it uses."""
        self._show, self._limited = show, limited
        async with self._changing:
            await self._update()

    async def _update(self) -> None:
        tracks = {track.light: track for track in self._show.tracks}
        self._names.update((track.light, track.name) for track in self._show.tracks)
        self._failed = {address: problem for address, problem in self._failed.items() if address in tracks}
        gone = [self._players.pop(address) for address in list(self._players) if address not in tracks]
        limited = self._limited
        await _all(
            *(player.stop() for player in gone),
            *(player.follow(tracks[address], limited=limited) for address, player in self._players.items()),
            *(
                self._add(track, limited)
                for address, track in tracks.items()
                if address not in self._players and address not in self._failed
            ),
        )

    async def _add(self, track: Track, limited: bool) -> None:
        try:
            player = _Player(await self._find(track.light), self.clock)
            await player.start(track, limited=limited)
        except LightError as err:
            self._failed[track.light] = str(err)
        else:
            self._players[track.light] = player

    def set_clock(self, position: float, playing: bool) -> None:
        """Say where the song is, in milliseconds."""
        self.clock.set(position, playing)
        for player in self._players.values():
            player.wake()

    async def stop(self) -> None:
        """Put the lights back to how they were."""
        async with self._changing:
            players, self._players = self._players, {}
            await _all(*(player.stop() for player in players.values()))


async def _all(*work: Awaitable[None]) -> None:
    """Finish all of it, even if a light cannot be reached for some."""
    for result in await asyncio.gather(*work, return_exceptions=True):
        if isinstance(result, BaseException) and not isinstance(result, LightError):
            raise result
