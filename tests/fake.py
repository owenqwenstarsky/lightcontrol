"""An H617A light strip at the Bluetooth boundary, answering in hand-written bytes, and a scanner that sees it."""

from __future__ import annotations

import asyncio
from collections.abc import Callable
from functools import reduce
from operator import xor
from types import SimpleNamespace

from bleak.backends.device import BLEDevice
from bleak.backends.scanner import AdvertisementData
from bleak.exc import BleakError

ADDRESS = "AA:BB:CC:DD:EE:FF"
NAME = "ihoment_H617A_EEFF"
SEGMENTS = 15
_SERVICE = "00010203-0405-0607-0809-0a0b0c0d1910"
_NOTIFY = "00010203-0405-0607-0809-0a0b0c0d2b10"
_WRITE = "00010203-0405-0607-0809-0a0b0c0d2b11"


def frame(*body: int) -> bytes:
    """Twenty bytes: the body, zeros, then every byte XORed together."""
    padded = bytes(body).ljust(19, b"\0")
    return padded + bytes([reduce(xor, padded)])


class FakeStrip:
    """The strip itself. It outlives any one connection."""

    def __init__(self) -> None:
        self.on = False
        self.brightness = 100
        self.mode: bytes | None = None  # a running scene or music mode; None shows the segments
        self.segments = [[100, 255, 255, 255] for _ in range(SEGMENTS)]  # brightness, red, green, blue
        self.commands: list[bytes] = []
        self.uploads: list[bytes] = []  # the body of each design, from its kind on
        self._receiving = b""
        self.refuse = False
        self.delay = 0.0  # seconds it takes over a command
        self.deaf = False  # still connected, but not answering
        self.clients: list[FakeClient] = []

    def answer(self, data: bytes) -> bytes | None:
        assert len(data) == 20 and reduce(xor, data) == 0, "bad checksum"
        if data[0] == 0xAA:
            return self._query(data)
        if data[0] == 0xA3:
            return self._upload(data)
        assert data[0] == 0x33
        self.commands.append(data)
        if not self.refuse:
            self._command(data)
        return frame(0x33, data[1], int(self.refuse))

    def _query(self, data: bytes) -> bytes:
        match data[1]:
            case 0x01:
                return frame(0xAA, 0x01, self.on)
            case 0x04:
                return frame(0xAA, 0x04, self.brightness)
            case 0x05:
                return frame(0xAA, 0x05, *(self.mode or b"\x15\x01"))
            case 0x06:
                return frame(0xAA, 0x06, *b"1.06.10")
            case 0x07:
                return frame(0xAA, 0x07, 0x03, *b"1.00.05")
            case 0xA5:
                page = self.segments[(data[2] - 1) * 3 : data[2] * 3]
                return frame(0xAA, 0xA5, data[2], *(value for segment in page for value in segment))
        raise AssertionError(f"unexpected query {data.hex(' ')}")

    def _command(self, data: bytes) -> None:
        match data[1], data[2], data[3]:
            case 0x01, on, _:
                self.on = bool(on)
            case 0x04, percent, _:
                self.brightness = percent
            case 0x05, 0x15, 0x01:
                self.mode = None
                kelvin = int.from_bytes(data[7:9], "big")
                self._paint(data[12:14], slice(1, 4), data[9:12] if kelvin else data[4:7])
            case 0x05, 0x15, 0x02:
                self._paint(data[5:7], slice(0, 1), data[4:5])
            case 0x05, 0x04 | 0x0A | 0x13, _:
                self.mode = data[2:5]
            case _:
                raise AssertionError(f"unexpected command {data.hex(' ')}")

    def _upload(self, data: bytes) -> bytes | None:
        """Packets numbered from 0, the last numbered 255. Only the last is answered."""
        self._receiving = data[4:19] if data[1] == 0 else self._receiving + data[2:19]
        if data[1] != 0xFF:
            return None
        self.uploads.append(self._receiving)
        return frame(0xA3, self._receiving[0], int(self.refuse))

    def _paint(self, mask: bytes, where: slice, values: bytes) -> None:
        for index, segment in enumerate(self.segments):
            if int.from_bytes(mask, "little") >> index & 1:
                segment[where] = values


class FakeClient:
    """One connection to the strip."""

    def __init__(self, strip: FakeStrip, on_lost: Callable[[FakeClient], None]) -> None:
        self.strip, self._on_lost, self.is_connected = strip, on_lost, True
        self._notify: Callable[[object, bytearray], None] | None = None
        characteristics = {
            uuid: SimpleNamespace(uuid=uuid, properties=[prop], max_write_without_response_size=20)
            for uuid, prop in ((_NOTIFY, "notify"), (_WRITE, "write-without-response"))
        }
        service = SimpleNamespace(get_characteristic=characteristics.get)
        self.services = SimpleNamespace(get_service={_SERVICE: service}.get)
        strip.clients.append(self)

    async def start_notify(self, _characteristic: object, callback: Callable[[object, bytearray], None]) -> None:
        self._notify = callback

    async def write_gatt_char(self, characteristic: SimpleNamespace, data: bytes, response: bool = False) -> None:
        if not self.is_connected:
            raise BleakError("Not connected")
        assert characteristic.uuid == _WRITE and self._notify is not None
        if self.strip.delay:
            await asyncio.sleep(self.strip.delay)
        if self.strip.deaf:
            return
        if (reply := self.strip.answer(bytes(data))) is not None:
            self._notify(characteristic, bytearray(reply))

    async def disconnect(self) -> None:
        self.is_connected = False

    def drop(self) -> None:
        """The light goes out of range."""
        self.is_connected = False
        self._on_lost(self)


class FakeScanner:
    """Reports `nearby`, a list of (address, name, signal strength), as soon as a scan starts."""

    nearby: list[tuple[str, str, int]] = []  # noqa: RUF012 - set by each test
    scans = 0

    def __init__(self, on_advertisement: Callable[[BLEDevice, AdvertisementData], None]) -> None:
        self._on_advertisement = on_advertisement

    async def __aenter__(self) -> FakeScanner:
        type(self).scans += 1
        for address, name, rssi in self.nearby:
            device = BLEDevice(address, name, None)
            self._on_advertisement(device, AdvertisementData(name, {}, {}, [], None, rssi, ()))
        return self

    async def __aexit__(self, *_: object) -> None:
        pass
