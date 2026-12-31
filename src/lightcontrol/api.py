"""A small REST API over the lights nearby, and a web app that uses it. There is no authentication: whoever can reach
the port controls the lights."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager, suppress
from pathlib import Path
from typing import Annotated, Any, Literal

from fastapi import FastAPI, Query, Request
from fastapi.responses import JSONResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field

from .bluetooth import SCAN_TIMEOUT, FoundLight, discover, find, match
from .colors import parse_color, to_hex
from .errors import (
    AmbiguousLightError,
    CommandRejectedError,
    InvalidRequestError,
    LightConnectionError,
    LightError,
    LightNotFoundError,
)
from .light import Light, LightState, SceneSpeed
from .live import Live
from .patterns import Pattern
from .songs import SongPlayer

_STATUS: dict[type[LightError], int] = {
    InvalidRequestError: 422,
    LightNotFoundError: 404,
    AmbiguousLightError: 409,
    CommandRejectedError: 502,
    LightConnectionError: 503,
}


class _Body(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)  # a misspelt field is an error, not ignored


class LightChange(_Body):
    on: bool | None = None
    brightness: int | None = None
    color: str | list[int] | None = None
    kelvin: int | None = None
    scene: str | None = None
    scene_speed: int | None = None
    music: str | None = None
    sensitivity: int | None = None
    video: str | None = None


class SegmentChange(_Body):
    segments: list[int]
    color: str | list[int] | None = None
    kelvin: int | None = None
    brightness: int | None = None


class PatternChange(_Body):
    name: str  # one of the light's patterns, or "Surprise" for a new random one
    speed: int | None = None


class Paint(_Body):
    colors: list[str | list[int]]  # one for each light along the strip; fewer repeat
    motion: str = "forward"
    speed: int = 50


class Picture(_Body):
    colors: list[str]  # one for each segment


class PartChange(_Body):
    on: bool


class BeatStart(_Body):
    song: str  # as `GET /beat` lists it
    light: str | None = None  # None only plays the song; the rest is about how the light pulses
    color: str | None = None  # None keeps the light's own
    bright: int = Field(100, ge=1, le=100)
    dim: int = Field(10, ge=1, le=100)
    delay: int = Field(0, ge=-2000, le=2000)  # milliseconds to show the light later, or earlier if negative
    flash_limit: bool = True  # at most three flashes a second; faster can trigger seizures in some people


class VolumeChange(_Body):
    volume: int = Field(ge=0, le=100)


class Beat(BaseModel):
    songs: list[str]  # paths from the songs folder, such as "Party/song.mp3"
    problem: str | None  # why songs cannot be played on this computer, if they cannot
    phase: Literal["idle", "starting", "playing", "stopping"]
    song: str | None
    light: str | None  # the address of the one pulsing, if any
    error: str | None  # why the last song failed, if it did
    volume: int  # in percent, for this song and the next ones


class NearbyLight(BaseModel):
    address: str
    name: str
    model: str
    rssi: int
    distance: float | None  # metres, roughly


class LightDetails(BaseModel):
    address: str
    name: str
    model: str
    firmware: str | None
    capabilities: list[str]
    kelvin_range: tuple[int, int] | None
    segment_count: int
    light_count: int  # how many lights can each be painted, or 0
    parts: list[str]
    state: LightState


class LiveEnd(BaseModel):
    restored: bool  # False if the light had shown something it says too little about to bring back
    state: LightState


class LightEffects(BaseModel):
    scenes: list[str]
    scene_speeds: dict[str, SceneSpeed]  # only the scenes whose speed can be chosen
    music: list[str]
    video: list[str]
    patterns: list[Pattern]
    motions: list[str]  # what painted lights can do


class _Lights:
    """The lights seen so far, and one `Light` for each that has been used."""

    def __init__(self, scan_timeout: float, idle_timeout: float | None) -> None:
        self._scan_timeout = scan_timeout
        self._idle_timeout = idle_timeout
        self._seen: dict[str, FoundLight] = {}
        self._open: dict[str, Light] = {}
        self._finding = asyncio.Lock()

    async def scan(self, timeout: float) -> list[FoundLight]:
        fresh = await discover(timeout)
        self._seen.update((found.address, found) for found in fresh)
        # A connected light stops announcing itself, so a scan alone would miss it.
        connected = [self._seen[address] for address, light in self._open.items() if light.connected]
        lights = {found.address: found for found in (*fresh, *connected)}
        return sorted(lights.values(), key=lambda found: found.rssi, reverse=True)

    async def get(self, target: str) -> Light:
        async with self._finding:
            if (found := match(list(self._seen.values()), target)) is None:
                found = await find(target, timeout=self._scan_timeout)
                self._seen[found.address] = found
            if (light := self._open.get(found.address)) is None:
                light = Light(found, scan_timeout=self._scan_timeout, idle_timeout=self._idle_timeout)
                self._open[found.address] = light
            return light

    async def close(self) -> None:
        await asyncio.gather(*(light.close() for light in self._open.values()), return_exceptions=True)


class _Shows:
    """The lights showing live pictures. A page can close without a word, so a light that gets no more pictures goes
    back to how it was."""

    def __init__(self, patience: float) -> None:
        self._patience = patience
        self._running: dict[str, tuple[Live, asyncio.Task[None]]] = {}
        self._locks: dict[str, asyncio.Lock] = {}  # a light must not start and stop at the same time
        self._latest: dict[str, float] = {}

    async def show(self, light: Light, colors: list[str]) -> None:
        address = light.address
        async with self._locks.setdefault(address, asyncio.Lock()):
            if address not in self._running:
                live = light.live()
                await live.start()
                self._running[address] = live, asyncio.create_task(self._watch(address))
            self._latest[address] = asyncio.get_running_loop().time()
            self._running[address][0].show(colors)

    async def stop(self, address: str) -> bool:
        """Whether the light is back to how it was."""
        async with self._locks.setdefault(address, asyncio.Lock()):
            return await self._stop(address)

    async def _stop(self, address: str) -> bool:
        if (running := self._running.pop(address, None)) is None:
            return True
        live, watch = running
        if watch is not asyncio.current_task():
            watch.cancel()
        return await live.stop()

    async def _watch(self, address: str) -> None:
        now = asyncio.get_running_loop().time
        while True:
            await asyncio.sleep(max(0.0, self._latest[address] + self._patience - now()))
            async with self._locks[address]:
                if now() >= self._latest[address] + self._patience:
                    with suppress(LightError):  # nobody is left to tell
                        await self._stop(address)
                    return

    async def close(self) -> None:
        await asyncio.gather(*(self.stop(address) for address in list(self._running)), return_exceptions=True)


class _WebApp(StaticFiles):
    """Browsers check for a newer version each time, so updating the package updates the app."""

    def file_response(self, *args: Any, **kwargs: Any) -> Response:
        response = super().file_response(*args, **kwargs)
        response.headers["Cache-Control"] = "no-cache"
        return response


def create_app(
    *,
    scan_timeout: float = SCAN_TIMEOUT,
    idle_timeout: float | None = None,
    songs: str | Path = "songs",
    live_timeout: float = 5.0,
) -> FastAPI:
    """`songs` is a folder of music to play. `live_timeout` is how many seconds a light waits for another
    live picture before it goes back to how it was."""
    lights = _Lights(scan_timeout, idle_timeout)
    shows = _Shows(live_timeout)
    player = SongPlayer(Path(songs))

    @asynccontextmanager
    async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
        yield
        await player.stop()
        await shows.close()
        await lights.close()

    app = FastAPI(
        title="lightcontrol",
        description="Control Govee lights over Bluetooth. `{light}` is an address, a Bluetooth name or a model.",
        lifespan=lifespan,
    )

    @app.exception_handler(LightError)
    async def failed(_request: Request, err: LightError) -> JSONResponse:
        status = next((code for kind, code in _STATUS.items() if isinstance(err, kind)), 500)
        return JSONResponse({"detail": str(err)}, status_code=status)

    @app.get("/lights")
    async def nearby(timeout: Annotated[float, Query(gt=0, le=60)] = scan_timeout) -> list[NearbyLight]:
        """Scan for lights, nearest first. Distances are rough estimates in metres, from signal strength."""
        return [
            NearbyLight(
                address=found.address,
                name=found.name,
                model=found.model or "",
                rssi=found.rssi,
                distance=found.distance,
            )
            for found in await lights.scan(timeout)
        ]

    @app.get("/lights/{light}")
    async def details(light: str) -> LightDetails:
        """What a light is, can do and is doing."""
        each = await lights.get(light)
        state = await each.refresh()
        return LightDetails(
            address=each.address,
            name=each.name,
            model=each.model,
            firmware=each.firmware,
            capabilities=sorted(each.capabilities),
            kelvin_range=each.kelvin_range,
            segment_count=each.segment_count,
            light_count=each.light_count,
            parts=list(each.parts),
            state=state,
        )

    @app.get("/lights/{light}/effects")
    async def effects(light: str) -> LightEffects:
        """The scenes, music modes, video modes and patterns a light offers."""
        each = await lights.get(light)
        await each.connect()
        return LightEffects(
            scenes=list(each.scenes),
            scene_speeds=each.scene_speeds,
            music=list(each.music_modes),
            video=list(each.video_modes),
            patterns=list(each.patterns),
            motions=list(each.motions),
        )

    @app.post("/lights/{light}")
    async def change(light: str, body: LightChange) -> LightState:
        """Change any of these together. Send only one of color, kelvin, scene, music and video."""
        each = await lights.get(light)
        await each.set(**body.model_dump())
        return each.state

    @app.post("/lights/{light}/on")
    async def on(light: str) -> LightState:
        each = await lights.get(light)
        await each.turn_on()
        return each.state

    @app.post("/lights/{light}/off")
    async def off(light: str) -> LightState:
        each = await lights.get(light)
        await each.turn_off()
        return each.state

    @app.post("/lights/{light}/toggle")
    async def toggle(light: str) -> LightState:
        each = await lights.get(light)
        await each.toggle()
        return each.state

    @app.post("/lights/{light}/segments")
    async def segments(light: str, body: SegmentChange) -> LightState:
        """Change some segments of a light, numbered from 1."""
        each = await lights.get(light)
        values: dict[str, Any] = body.model_dump()
        await each.set_segments(values.pop("segments"), **values)
        return each.state

    @app.post("/lights/{light}/pattern")
    async def pattern(light: str, body: PatternChange) -> LightState:
        """Start one of the light's patterns, or "Surprise" for a random one. The light runs it by itself."""
        each = await lights.get(light)
        await each.set_pattern(body.name, speed=body.speed)
        return each.state

    @app.post("/lights/{light}/paint")
    async def paint(light: str, body: Paint) -> LightState:
        """Give every light along the strip its own colour, and set them moving."""
        each = await lights.get(light)
        await each.paint(body.colors, motion=body.motion, speed=body.speed)
        return each.state

    @app.post("/lights/{light}/live", status_code=204)
    async def live(light: str, body: Picture) -> None:
        """Show a picture that is about to change, for games and animation: a colour for each segment, up to about
        ten colours a second. Send one at least every few seconds, or the light goes back to how it was."""
        await shows.show(await lights.get(light), body.colors)

    @app.post("/lights/{light}/live/stop")
    async def live_stop(light: str) -> LiveEnd:
        """Put the light back to how it was before the first live picture."""
        each = await lights.get(light)
        await each.connect()
        restored = await shows.stop(each.address)
        return LiveEnd(restored=restored, state=each.state)

    @app.post("/lights/{light}/parts/{part}")
    async def part(light: str, part: str, body: PartChange) -> LightState:
        """Switch one part of a lamp made of separate lights."""
        each = await lights.get(light)
        await each.set_part(part, body.on)
        return each.state

    async def beat_now() -> Beat:
        songs = await asyncio.to_thread(player.songs)  # many folders take a while, and lights should not wait for them
        now = player.now
        return Beat(
            songs=songs,
            problem=player.problem,
            phase=now.phase,
            song=now.song,
            light=now.light,
            error=now.error,
            volume=player.volume,
        )

    @app.get("/beat")
    async def beat() -> Beat:
        """The songs there are to play, and what is playing."""
        return await beat_now()

    @app.post("/beat")
    async def play(request: Request, body: BeatStart) -> Beat:
        """Play a song on the computer running this API, pulsing a light to its beat. Without a `light` it only plays,
        and every light stays as it is. Replaces any song playing."""
        host, port = request.scope["server"]  # the address this request arrived at
        url = f"http://{f'[{host}]' if ':' in host else host}:{port}"
        if body.light is None:
            if unused := body.model_fields_set - {"song", "light"}:
                raise InvalidRequestError(f"without a light there is no use for {', '.join(sorted(unused))}")
            await player.play(body.song, None, url, [])
            return await beat_now()
        if body.dim >= body.bright:
            raise InvalidRequestError("dim must be lower than bright")
        options = ["--bright", str(body.bright), "--dim", str(body.dim), f"--delay={body.delay}"]
        if not body.flash_limit:
            options.append("--no-flash-limit")
        if body.color is not None:
            options.append(to_hex(parse_color(body.color)))
        each = await lights.get(body.light)
        await player.play(body.song, each.address, url, options)
        return await beat_now()

    @app.post("/beat/volume", status_code=204)
    async def volume(body: VolumeChange) -> None:
        """Change how loud songs are: the one playing, at once, and the next ones. It leaves the computer's own volume
        alone."""
        player.set_volume(body.volume)

    @app.post("/beat/stop")
    async def stop() -> Beat:
        """Stop the song and put the light back to how it was."""
        await player.stop()
        return await beat_now()

    app.mount("/", _WebApp(directory=Path(__file__).with_name("web"), html=True))
    return app
