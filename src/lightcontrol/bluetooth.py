"""Find Govee lights nearby and open Bluetooth connections to them."""

from __future__ import annotations

import asyncio
import sys
from collections.abc import Callable, Mapping
from contextlib import suppress
from dataclasses import dataclass, field
from statistics import median_low

from bleak import BleakClient, BleakScanner
from bleak.backends.device import BLEDevice
from bleak.backends.scanner import AdvertisementData
from bleak.exc import BleakError
from bleak_retry_connector import BleakClientWithServiceCache, BleakNotFoundError, establish_connection, get_device

from ._engine.models.identity import discovery_sku
from ._engine.models.registry import MODELS, model_from_ble_name, resolve_model
from ._engine.protocol.advertisement import protocol_ids
from .errors import AmbiguousLightError, InvalidRequestError, LightConnectionError, LightNotFoundError

SCAN_TIMEOUT = 5.0
NO_SIGNAL = -127  # stands for a signal strength the system did not give

# Typical figures for Bluetooth indoors. Lights do not say how strongly they transmit, so distances are rough.
_RSSI_AT_ONE_METRE = -59
_PATH_LOSS = 2.5  # 2 in open space, more with walls and furniture about

SUPPORTED_MODELS: tuple[str, ...] = tuple(sorted(MODELS))

_LINUX = sys.platform == "linux"
_scanning = asyncio.Lock()  # some Bluetooth stacks allow one scan at a time


@dataclass(frozen=True)
class FoundLight:
    """A light seen nearby. `address` is a MAC address, or on macOS an ID that only this Mac uses."""

    address: str
    name: str
    model: str | None
    rssi: int  # typical signal strength in dBm: closer to zero is stronger
    device: BLEDevice = field(repr=False, compare=False)
    manufacturer_data: Mapping[int, bytes] = field(repr=False, compare=False)

    @property
    def supported(self) -> bool:
        return self.model in MODELS

    @property
    def distance(self) -> float | None:
        """Roughly how many metres away it is, judging by its signal. Walls, furniture and the light's own radio all
        sway this, so it can easily be half or double the truth. None if the signal strength is unknown."""
        if self.rssi == NO_SIGNAL:
            return None
        return round(10 ** ((_RSSI_AT_ONE_METRE - self.rssi) / (10 * _PATH_LOSS)), 1)


def check_model(model: str) -> str:
    if (sku := resolve_model(model)) is None:
        raise InvalidRequestError(f"{model} is not a supported model: {', '.join(SUPPORTED_MODELS)}")
    return sku


async def _scan(timeout: float, done: Callable[[FoundLight], bool] | None = None) -> list[FoundLight]:
    """Listen for `timeout` seconds, or until `done` accepts a device. Nearest first, of any make."""
    seen: dict[str, FoundLight] = {}
    signals: dict[str, list[int]] = {}
    finished = asyncio.Event()

    def on_advertisement(device: BLEDevice, advertisement: AdvertisementData) -> None:
        # The name and the maker's data can arrive in separate packets, so join them up.
        before = seen.get(device.address)
        name = advertisement.local_name or (before.name if before else "") or device.name or ""
        data = {**(before.manufacturer_data if before else {}), **advertisement.manufacturer_data}
        model = model_from_ble_name(name) or discovery_sku(name)
        # One packet can be 20 dB stronger than the next, so go by the middle of all those heard. Systems report 127
        # or -127 when they have no reading.
        heard = signals.setdefault(device.address, [])
        if NO_SIGNAL < advertisement.rssi < 0:
            heard.append(advertisement.rssi)
        rssi = median_low(heard) if heard else NO_SIGNAL
        found = FoundLight(device.address, name, model, rssi, device, data)
        seen[device.address] = found
        if done is not None and done(found):
            finished.set()

    try:
        async with _scanning, BleakScanner(on_advertisement):
            with suppress(TimeoutError):
                await asyncio.wait_for(finished.wait(), timeout)
    except (BleakError, OSError) as err:
        raise LightConnectionError(f"could not scan for Bluetooth devices: {err}") from err
    return sorted(seen.values(), key=lambda found: found.rssi, reverse=True)


async def discover(timeout: float = SCAN_TIMEOUT, *, include_unsupported: bool = False) -> list[FoundLight]:
    """The Govee lights nearby, nearest first, going by signal strength.

    `include_unsupported` adds Govee devices this package has no protocol for.
    """
    return [found for found in await _scan(timeout) if found.model and (found.supported or include_unsupported)]


def match(lights: list[FoundLight], target: str | None) -> FoundLight | None:
    """The one light with this address, name or model; with no target, the only light there is."""
    if target is None:
        matches = lights
    else:
        wanted = target.strip().casefold()
        exact = [light for light in lights if wanted in (light.address.casefold(), light.name.casefold())]
        matches = exact or [light for light in lights if light.model and wanted == light.model.casefold()]
    if len(matches) > 1:
        listed = ", ".join(f"{light.name} ({light.address})" for light in matches)
        raise AmbiguousLightError(f"several lights match, use one of their addresses or names: {listed}")
    return matches[0] if matches else None


async def find(target: str | None = None, *, model: str | None = None, timeout: float = SCAN_TIMEOUT) -> FoundLight:
    """Scan for one light. An address or name returns as soon as it is seen; otherwise the whole scan is needed,
    to be sure only one light matches."""
    unique = target is not None and resolve_model(target) is None

    def identified(found: FoundLight) -> bool:
        if match([found], target) is None:
            return False
        # The name, which gives the model, may come in a later packet. So may an ID that tells some models apart.
        if (sku := model or found.model) is None:
            return False
        product = MODELS.get(sku)
        return (
            product is None or not product.awaits_protocol_id(found.name) or bool(protocol_ids(found.manufacturer_data))
        )

    nearby = await _scan(timeout, identified if unique else None)
    if not unique:
        nearby = [found for found in nearby if found.supported]
    if (found := match(nearby, target)) is None:
        wanted = "no supported Govee light" if target is None else f"no light matching {target!r}"
        raise LightNotFoundError(
            f"{wanted} was seen nearby. Check that it is powered, in range, and not connected to the Govee app"
        )
    return found


async def open_connection(found: FoundLight, on_lost: Callable[[BleakClient], None]) -> BleakClient:
    """Raises BleakNotFoundError if the system no longer knows the light, so that the caller can scan again."""
    # Linux forgets a light half a minute after it was last seen. Connecting would keep trying for another 36 seconds
    # before saying so, so ask first.
    if _LINUX and await get_device(found.address) is None:
        raise BleakNotFoundError(f"{found.name or found.address} has not been seen for a while")
    return await establish_connection(
        BleakClientWithServiceCache, found.device, found.name or found.address, disconnected_callback=on_lost
    )
