"""A small REST API over the lights nearby, and a web app that uses it. There is no authentication: whoever can reach
the port controls the lights."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator, Awaitable, Callable, Coroutine
from contextlib import asynccontextmanager, suppress
from pathlib import Path
from typing import Annotated, Any, Literal

from fastapi import FastAPI, Query, Request
from fastapi.responses import FileResponse, JSONResponse, Response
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
from .performer import Performance
from .show import Show, ShowStore, StaleShowError, Warnings, warnings
from .songs import SongPlayer

_STATUS: dict[type[LightError], int] = {
    InvalidRequestError: 422,
    LightNotFoundError: 404,
    AmbiguousLightError: 409,
    StaleShowError: 409,
    CommandRejectedError: 502,
    LightConnectionError: 503,
}
_SOUNDS = {".mp3": "audio/mpeg", ".wav": "audio/wav", ".flac": "audio/flac", ".ogg": "audio/ogg"}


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
    timed: list[str]  # the songs that have a timed show
    phase: Literal["idle", "starting", "playing", "stopping"]
    song: str | None
    light: str | None  # the address of the one pulsing, if any; a timed show says itself which lights it uses
    show: bool  # whether it is a timed show that is playing
    problems: list[str]  # what is wrong with the lights of that show, while the rest go on
    error: str | None  # why the last song failed, if it did
    volume: int  # in percent, for this song and the next ones


class ShowStart(_Body):
    song: str
    flash_limit: bool = True  # hold back whatever would flash more than three times a second


class ShowPreview(ShowStart):
    position: float = Field(ge=-1000, le=24 * 60 * 60 * 1000)  # where the song is, in milliseconds
    playing: bool


class PreviewStatus(BaseModel):
    lights: dict[str, str | None]  # by address: what is wrong, or None. Lights not ready yet are left out


class SavedShow(BaseModel):
    show: Show
    warnings: list[Warnings]  # one for each track


class Saved(BaseModel):
    revision: int
    warnings: list[Warnings]


class SongAnalysis(BaseModel):
    duration: float  # seconds
    beats: list[float]
    peaks: list[int]  # how loud it is, from 0 to 100, a hundred times a second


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


class _Preview:
    """The timed show that a page is editing, on its lights. The page plays the song itself and says where it is. As a
    page can close without a word, the lights go back to how they were when it says nothing for a while."""

    def __init__(self, patience: float) -> None:
        self._patience = patience
        self._performance: Performance | None = None
        self._song: str | None = None
        self._limited = True
        self._latest = 0.0
        self._work: set[asyncio.Task[None]] = set()  # connecting takes a while, and pages should not wait for it
        self._watching: asyncio.Task[None] | None = None
        self._changing = asyncio.Lock()

    @property
    def lights(self) -> frozenset[str]:
        return self._performance.lights if self._performance is not None else frozenset()

    async def tell(
        self, body: ShowPreview, load: Callable[[], Awaitable[Show]], find: Callable[[str], Awaitable[Light]]
    ) -> PreviewStatus:
        async with self._changing:
            if self._performance is not None and self._song != body.song:
                raise InvalidRequestError(f"the lights are following {self._song!r} in another page")
            if (performance := self._performance) is None:
                performance = Performance(await load(), find, limited=body.flash_limit)
                self._performance, self._song, self._limited = performance, body.song, body.flash_limit
                self._watching = asyncio.create_task(self._watch())
                self._begin(performance.start())
            elif body.flash_limit != self._limited:
                self._limited = body.flash_limit
                self._begin(performance.update(await load(), limited=body.flash_limit))
            self._latest = asyncio.get_running_loop().time()
            performance.set_clock(body.position, body.playing)
            return PreviewStatus(lights=performance.status)

    def changed(self, song: str, show: Show) -> None:
        """A show was saved."""
        if self._performance is not None and self._song == song:
            self._begin(self._performance.update(show, limited=self._limited))

    def _begin(self, work: Coroutine[Any, Any, None]) -> None:
        task = asyncio.create_task(work)
        self._work.add(task)
        task.add_done_callback(self._work.discard)

    async def _watch(self) -> None:
        now = asyncio.get_running_loop().time
        while (left := self._latest + self._patience - now()) > 0:
            await asyncio.sleep(left)
        self._watching = None  # so that stopping does not cancel this
        await self.stop()

    async def stop(self) -> None:
        async with self._changing:
            performance, self._performance, self._song = self._performance, None, None
            if self._watching is not None:
                self._watching.cancel()
                self._watching = None
            if performance is not None:
                await asyncio.gather(*self._work, return_exceptions=True)
                await performance.stop()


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
    """`songs` is a folder of music to play, where timed shows are saved too. `live_timeout` is how many seconds a light
    waits for another live picture, or for news from the page that edits a timed show, before it goes back to how it
    was."""
    lights = _Lights(scan_timeout, idle_timeout)
    shows = _Shows(live_timeout)
    player = SongPlayer(Path(songs))
    store = ShowStore(Path(songs))
    saving = asyncio.Lock()
    preview = _Preview(live_timeout)

    @asynccontextmanager
    async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
        yield
        await player.stop()
        await preview.stop()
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
        each = await lights.get(light)
        if each.address in player.performing | preview.lights:
            raise InvalidRequestError("a timed song is using this light")
        await shows.show(each, body.colors)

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
        def find() -> tuple[list[str], list[str]]:
            songs = player.songs()
            return songs, [song for song in songs if store.has(song)]

        songs, timed = await asyncio.to_thread(find)  # many folders take a while, and lights should not wait for them
        now = player.now
        return Beat(
            songs=songs,
            timed=timed,
            problem=player.problem,
            phase=now.phase,
            song=now.song,
            light=now.light,
            show=now.timed,
            problems=player.problems,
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
            await preview.stop()  # its page plays the song too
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
        await preview.stop()
        await player.play(body.song, each.address, url, options)
        return await beat_now()

    @app.post("/beat/volume", status_code=204)
    async def volume(body: VolumeChange) -> None:
        """Change how loud songs are: the one playing, at once, and the next ones. It leaves the computer's own volume
        alone."""
        player.set_volume(body.volume)

    @app.post("/beat/stop")
    async def stop() -> Beat:
        """Stop the song and put the lights back to how they were."""
        await player.stop()
        return await beat_now()

    @app.get("/song/audio")
    async def audio(song: str) -> FileResponse:
        """A song itself, for the page that edits its timed show to play."""
        path = await player.check(song)
        return FileResponse(path, media_type=_SOUNDS.get(Path(song).suffix.lower()))

    @app.get("/song/analysis")
    async def analysis(song: str) -> SongAnalysis:
        """How long a song is, where its beats are and how loud it is. It takes a while the first time."""
        return SongAnalysis(**await player.analyse(song))

    @app.get("/show")
    async def load_show(song: str) -> SavedShow:
        """A song's timed show: what each light does at each moment. It is empty, with revision 0, if there is none."""
        await player.check(song)
        show = await asyncio.to_thread(store.load, song)
        return SavedShow(show=show, warnings=await asyncio.to_thread(warnings, show))

    @app.put("/show")
    async def save_show(song: str, body: Show) -> Saved:
        """Save a song's timed show, beside the song. Its revision must be the one it was changed from. If it was saved
        elsewhere since then, the answer is 409 and nothing changes."""
        await player.check(song)
        async with saving:
            show = await asyncio.to_thread(store.save, song, body)
        preview.changed(song, show)
        return Saved(revision=show.revision, warnings=await asyncio.to_thread(warnings, show))

    @app.delete("/show", status_code=204)
    async def delete_show(song: str, revision: int) -> None:
        """Delete a song's timed show, if this is its latest revision. The song stays."""
        await player.check(song)
        async with saving:
            await asyncio.to_thread(store.delete, song, revision)
        preview.changed(song, Show())

    async def end_games(show: Show) -> None:
        """Free a show's lights from live pictures."""
        for track in show.tracks:
            with suppress(LightError):  # the show will say so itself
                await shows.stop(track.light)

    @app.post("/show/play")
    async def play_show(body: ShowStart) -> Beat:
        """Play a song on the computer running this API while its lights perform its timed show. Replaces any song
        playing. Lights that cannot be reached are left out."""
        await player.check(body.song)
        show = await asyncio.to_thread(store.load, body.song)
        if not show.tracks:
            raise InvalidRequestError("this song has no timed show yet")
        await preview.stop()
        await end_games(show)
        await player.perform(body.song, Performance(show, lights.get, limited=body.flash_limit))
        return await beat_now()

    @app.post("/show/preview")
    async def preview_show(body: ShowPreview) -> PreviewStatus:
        """Make the lights follow a timed show while a page plays its song. Say where the song is whenever that changes,
        and every second or so, or the lights go back to how they were. They follow each change that is saved."""
        if player.now.phase != "idle":
            raise InvalidRequestError("a song is playing on the computer; stop it first")

        async def load() -> Show:
            await player.check(body.song)
            show = await asyncio.to_thread(store.load, body.song)
            await end_games(show)
            return show

        return await preview.tell(body, load, lights.get)

    @app.post("/show/preview/stop", status_code=204)
    async def stop_preview() -> None:
        """Put the lights back to how they were."""
        await preview.stop()

    app.mount("/", _WebApp(directory=Path(__file__).with_name("web"), html=True))
    return app
