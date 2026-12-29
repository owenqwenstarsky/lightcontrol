"""The same API without async, for scripts and notebooks.

from lightcontrol.sync import Light

with Light("H6199") as light:
    light.set_color("orange")
"""

from __future__ import annotations

import asyncio
import atexit
import threading
from collections.abc import Coroutine, Iterable, Sequence
from contextlib import suppress
from functools import cache
from types import TracebackType
from typing import Any, Self

from . import light as _light
from .bluetooth import SCAN_TIMEOUT, FoundLight
from .bluetooth import discover as _discover
from .colors import Color
from .light import LightState, SceneSpeed
from .live import Live as _Live
from .patterns import Pattern

__all__ = ["Light", "Live", "discover"]


@cache
def _loop() -> asyncio.AbstractEventLoop:
    """One background event loop, shared by every light in the process."""
    loop = asyncio.new_event_loop()
    threading.Thread(target=loop.run_forever, name="lightcontrol", daemon=True).start()
    atexit.register(_finish, loop)
    return loop


def _finish(loop: asyncio.AbstractEventLoop) -> None:
    """End what the loop is doing, as `asyncio.run` does. Linux keeps a light connected after the program that used it
    is gone, where nothing else can find it. Bleak disconnects it when its tasks are cancelled."""

    async def cancel() -> None:
        tasks = asyncio.all_tasks() - {asyncio.current_task()}
        for task in tasks:
            task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)

    with suppress(Exception):  # the program is ending anyway
        asyncio.run_coroutine_threadsafe(cancel(), loop).result(timeout=5)


def _run[T](work: Coroutine[Any, Any, T]) -> T:
    future = asyncio.run_coroutine_threadsafe(work, _loop())
    try:
        return future.result()
    except BaseException:
        future.cancel()  # Ctrl+C stops the work too
        raise


def discover(timeout: float = SCAN_TIMEOUT, *, include_unsupported: bool = False) -> list[FoundLight]:
    """The Govee lights nearby, nearest first, going by signal strength."""
    return _run(_discover(timeout, include_unsupported=include_unsupported))


class Live:
    """`lightcontrol.Live` with plain methods; see it for what each one does."""

    def __init__(self, live: _Live) -> None:
        self._live = live

    def __enter__(self) -> Self:
        self.start()
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, traceback: TracebackType | None
    ) -> None:
        self.stop()

    def start(self) -> None:
        _run(self._live.start())

    def stop(self) -> bool:
        return _run(self._live.stop())

    def show(self, colors: Sequence[Color]) -> None:
        async def show() -> None:
            self._live.show(colors)

        _run(show())


class Light:
    """`lightcontrol.Light` with plain methods; see it for what each one does."""

    def __init__(
        self,
        target: str | FoundLight | None = None,
        *,
        model: str | None = None,
        scan_timeout: float = SCAN_TIMEOUT,
        idle_timeout: float | None = None,
    ) -> None:
        self._light = _light.Light(target, model=model, scan_timeout=scan_timeout, idle_timeout=idle_timeout)

    def __enter__(self) -> Self:
        self.connect()
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, traceback: TracebackType | None
    ) -> None:
        self.close()

    def connect(self) -> None:
        _run(self._light.connect())

    def close(self) -> None:
        _run(self._light.close())

    def set(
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
        return _run(
            self._light.set(
                on=on,
                brightness=brightness,
                color=color,
                kelvin=kelvin,
                scene=scene,
                scene_speed=scene_speed,
                music=music,
                sensitivity=sensitivity,
                video=video,
            )
        )

    def turn_on(self) -> bool:
        return _run(self._light.turn_on())

    def turn_off(self) -> bool:
        return _run(self._light.turn_off())

    def toggle(self) -> bool:
        return _run(self._light.toggle())

    def set_brightness(self, percent: int) -> bool:
        return _run(self._light.set_brightness(percent))

    def set_color(self, color: Color) -> bool:
        return _run(self._light.set_color(color))

    def set_white(self, kelvin: int) -> bool:
        return _run(self._light.set_white(kelvin))

    def set_scene(self, name: str, *, speed: int | None = None) -> bool:
        return _run(self._light.set_scene(name, speed=speed))

    def set_music(self, mode: str, *, sensitivity: int | None = None) -> bool:
        return _run(self._light.set_music(mode, sensitivity=sensitivity))

    def set_video(self, mode: str) -> bool:
        return _run(self._light.set_video(mode))

    def paint(self, colors: Sequence[Color], *, motion: str = "forward", speed: int = 50) -> bool:
        return _run(self._light.paint(colors, motion=motion, speed=speed))

    def set_pattern(self, name: str, *, speed: int | None = None) -> bool:
        return _run(self._light.set_pattern(name, speed=speed))

    def set_segments(
        self,
        segments: Iterable[int],
        *,
        color: Color | None = None,
        kelvin: int | None = None,
        brightness: int | None = None,
    ) -> bool:
        return _run(self._light.set_segments(segments, color=color, kelvin=kelvin, brightness=brightness))

    def set_part(self, name: str, on: bool) -> bool:
        return _run(self._light.set_part(name, on))

    def live(self) -> Live:
        return Live(self._light.live())

    def restore(self, before: LightState) -> bool:
        return _run(self._light.restore(before))

    def refresh(self) -> LightState:
        return _run(self._light.refresh())

    @property
    def state(self) -> LightState:
        return self._light.state

    @property
    def connected(self) -> bool:
        return self._light.connected

    @property
    def address(self) -> str:
        return self._light.address

    @property
    def name(self) -> str:
        return self._light.name

    @property
    def model(self) -> str:
        return self._light.model

    @property
    def firmware(self) -> str | None:
        return self._light.firmware

    @property
    def capabilities(self) -> frozenset[str]:
        return self._light.capabilities

    @property
    def kelvin_range(self) -> tuple[int, int] | None:
        return self._light.kelvin_range

    @property
    def segment_count(self) -> int:
        return self._light.segment_count

    @property
    def parts(self) -> tuple[str, ...]:
        return self._light.parts

    @property
    def scenes(self) -> tuple[str, ...]:
        return self._light.scenes

    @property
    def light_count(self) -> int:
        return self._light.light_count

    @property
    def motions(self) -> tuple[str, ...]:
        return self._light.motions

    @property
    def patterns(self) -> tuple[Pattern, ...]:
        return self._light.patterns

    @property
    def scene_speeds(self) -> dict[str, SceneSpeed]:
        return self._light.scene_speeds

    @property
    def music_modes(self) -> tuple[str, ...]:
        return self._light.music_modes

    @property
    def video_modes(self) -> tuple[str, ...]:
        return self._light.video_modes
