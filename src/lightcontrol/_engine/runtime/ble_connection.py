"""Recognise and clear stale Bluetooth service caches. Opening a connection is left to the caller."""

from __future__ import annotations

import asyncio
import logging
from collections.abc import Awaitable, Callable
from typing import cast

from bleak import BleakClient
from bleak.exc import BleakCharacteristicNotFoundError, BleakDBusError, BleakError, BleakGATTProtocolError
from bleak_retry_connector import BleakClientWithServiceCache

_LOGGER = logging.getLogger(__name__)

DISCONNECT_TIMEOUT = 10

# Opens a connection; the argument is told when that connection ends.
type Connect = Callable[[Callable[[BleakClient], None]], Awaitable[BleakClient]]

# ATT error codes saying the cached service table no longer matches the lamp (#662, #765): invalid handle,
# attribute not found, database out of sync.
_STALE_CODES = frozenset({0x01, 0x0A, 0x12})
# BlueZ errors for a GATT object that has gone from its cached tree.
_STALE_DBUS_ERRORS = frozenset({"org.bluez.Error.DoesNotExist", "org.freedesktop.DBus.Error.UnknownObject"})
DBUS_NO_REPLY = "org.freedesktop.DBus.Error.NoReply"  # the call timed out, so it may have run
_STALE_BLUEZ_KEY = ("org.bluez.GattService1",)  # bleak's KeyError for a vanished service


def is_stale_gatt_error(err: BaseException) -> bool:
    """Whether a failure, or one it was raised from, says the cached service table is out of date. Typed errors only:
    bleak's own, BlueZ's, and the ATT code an ESPHome proxy passes on. HA's library covers only the connect itself."""
    pending, seen = [err], set()
    while pending:
        current = pending.pop()
        if id(current) in seen:
            continue
        seen.add(id(current))
        proxy_code = getattr(getattr(current, "error", None), "error", None)
        if (
            isinstance(current, BleakCharacteristicNotFoundError)
            or (isinstance(current, BleakGATTProtocolError) and current.code in _STALE_CODES)
            or (isinstance(current, BleakDBusError) and current.dbus_error in _STALE_DBUS_ERRORS)
            or (isinstance(current, KeyError) and current.args == _STALE_BLUEZ_KEY)
            or (isinstance(proxy_code, int) and not isinstance(proxy_code, bool) and proxy_code in _STALE_CODES)
        ):
            return True
        pending += [link for link in (current.__cause__, current.__context__) if link is not None]
    return False


async def async_clear_gatt_cache(client: BleakClient) -> None:
    """Ask the connected client's backend to invalidate stale services."""
    try:
        async with asyncio.timeout(DISCONNECT_TIMEOUT):
            await cast(BleakClientWithServiceCache, client).clear_cache()
    except Exception as err:  # noqa: BLE001 - a failed clear only costs the next connect a retry
        _LOGGER.debug("GATT cache clear failed: %s", type(err).__name__)
