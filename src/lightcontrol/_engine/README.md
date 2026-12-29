# Where this code comes from

`models/`, `protocol/` and `runtime/` are copied from
[teh-hippo/ha-govee-led-ble](https://github.com/teh-hippo/ha-govee-led-ble), release `v10.0.0-rc.5`
(commit `7f733bf`), under the MIT licence in [LICENSE](LICENSE). They come from the release's
`ha_govee_led_ble.zip`, which includes `protocol/generated/`: Python compiled from the `.ksy` protocol schemas
kept in that repository.

Only what was needed to run without Home Assistant was changed:

- `runtime/ble_connection.py`: finding and connecting to the light was removed; the caller passes in a function
  that opens a connection.
- `runtime/link.py`, `runtime/device.py`, `runtime/commands.py`: Home Assistant timers and tasks became `asyncio`
  ones, and `hass` became that connect function.
- Everywhere: `from __future__ import annotations` and parenthesised `except (A, B)`, so it runs on Python 3.12;
  generated modules import each other relatively; the `.ksy` files were left out.

Protocol fixes belong upstream. To take a newer release, copy the three folders again and repeat these changes.
