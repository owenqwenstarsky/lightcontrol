from __future__ import annotations

import asyncio
import inspect

import pytest

import lightcontrol
from lightcontrol import sync
from lightcontrol.cli import main

from .fake import ADDRESS, FakeStrip


def test_the_plain_api_controls_a_light(strip: FakeStrip) -> None:
    (found,) = sync.discover(0.01)
    with sync.Light(found) as light:
        assert light.set_color("orange") is True
        assert light.state.color == "#ff7f00" and light.model == "H617A"
        with pytest.raises(lightcontrol.InvalidRequestError):
            light.set_brightness(0)
    assert strip.on and not strip.clients[0].is_connected


def test_the_plain_api_offers_everything_the_async_one_does() -> None:
    def members(kind: type) -> dict[str, list[str]]:
        found = inspect.getmembers(kind, lambda each: inspect.isfunction(each) or isinstance(each, property))
        return {
            name: [] if isinstance(each, property) else list(inspect.signature(each).parameters)
            for name, each in found
            if not name.startswith("_") and name != "found"
        }

    assert members(sync.Light) == members(lightcontrol.Light)


def test_scan_command(capsys, scanner) -> None:
    scanner.nearby.append(("1", "GVH5075_1234", -80))
    assert main(["scan", "--timeout", "0.01"]) == 0
    first, second = capsys.readouterr().out.splitlines()
    assert ADDRESS in first and "H617A" in first and "not supported" not in first
    assert "H5075" in second and "not supported" in second


def test_the_end_of_the_program_ends_what_was_going_on(monkeypatch) -> None:
    """Bleak disconnects a light when its task is cancelled, and Linux would keep it connected otherwise."""
    at_exit, ended = [], []

    async def connection() -> None:
        try:
            await asyncio.Event().wait()
        finally:
            await asyncio.sleep(0)  # telling the system takes a moment
            ended.append(True)

    monkeypatch.setattr(sync.atexit, "register", lambda *call: at_exit.append(call))
    loop = sync._loop.__wrapped__()

    async def start() -> None:
        loop.connection = asyncio.create_task(connection())
        await asyncio.sleep(0)

    asyncio.run_coroutine_threadsafe(start(), loop).result(5)
    ((finish, *arguments),) = at_exit
    finish(*arguments)
    assert ended == [True]
    loop.call_soon_threadsafe(loop.stop)
