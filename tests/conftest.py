from __future__ import annotations

import pytest

from lightcontrol import bluetooth
from lightcontrol import light as light_module

from .fake import ADDRESS, NAME, FakeClient, FakeScanner, FakeStrip


@pytest.fixture(autouse=True)
def scanner(monkeypatch: pytest.MonkeyPatch) -> type[FakeScanner]:
    """No test may touch the computer's Bluetooth."""
    FakeScanner.nearby = [(ADDRESS, NAME, -50)]
    FakeScanner.scans = 0
    monkeypatch.setattr(bluetooth, "BleakScanner", FakeScanner)
    return FakeScanner


@pytest.fixture(autouse=True)
def strip(monkeypatch: pytest.MonkeyPatch) -> FakeStrip:
    strip = FakeStrip()

    async def connect(_found: object, on_lost: object) -> FakeClient:
        return FakeClient(strip, on_lost)  # type: ignore[arg-type]

    monkeypatch.setattr(light_module, "open_connection", connect)
    return strip
