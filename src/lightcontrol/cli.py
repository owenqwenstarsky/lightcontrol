"""`lightcontrol scan` and `lightcontrol serve`."""

from __future__ import annotations

import argparse
import asyncio
import logging
import socket
import sys

from .bluetooth import SCAN_TIMEOUT, discover
from .errors import LightError


def _scan(timeout: float) -> int:
    try:
        lights = asyncio.run(discover(timeout, include_unsupported=True))
    except LightError as err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    if not lights:
        print("No Govee lights seen. Check that they are powered, in range, and not connected to the Govee app.")
    widest = max((len(found.name) for found in lights), default=0)
    for found in lights:
        distance = "distance unknown" if found.distance is None else f"about {found.distance:g} m ({found.rssi} dBm)"
        note = "" if found.supported else "  (not supported)"
        print(f"{found.address}  {found.model}  {found.name:<{widest}}  {distance}{note}")
    return 0


def _own_address() -> str | None:
    """This computer's address on the local network. Connecting a UDP socket picks a route but sends nothing."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
        try:
            probe.connect(("192.0.2.1", 9))
        except OSError:
            return None
        return probe.getsockname()[0]


class _Quieter(logging.Filter):
    """Leaves out the many live pictures of a game and the many times that a song being edited says where it is, which
    would bury everything else the server says."""

    def filter(self, record: logging.LogRecord) -> bool:
        match record.args:
            case (_, "POST", str(path), _, int(status)):
                return status >= 400 or not path.endswith(("/live", "/show/preview"))
        return True


def _serve(host: str, port: int, idle_timeout: float | None, songs: str) -> int:
    try:
        import uvicorn

        from .api import create_app
    except ModuleNotFoundError as err:
        print(
            f"error: {err.name} is missing; the server needs: pip install fastapi uvicorn",
            file=sys.stderr,
        )
        return 1
    if host == "0.0.0.0":
        print(f"On this computer: http://127.0.0.1:{port}")
        if address := _own_address():
            print(f"On your phone, on the same Wi-Fi: http://{address}:{port}")
    else:
        print(f"Open http://{host}:{port}")
        if host == "127.0.0.1":
            print("To use it from your phone too, add --host 0.0.0.0")
    sys.stdout.flush()
    logging.getLogger("uvicorn.access").addFilter(_Quieter())
    uvicorn.run(create_app(idle_timeout=idle_timeout, songs=songs), host=host, port=port)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="lightcontrol", description="Control Govee lights over Bluetooth.")
    commands = parser.add_subparsers(dest="command", required=True)

    scan = commands.add_parser("scan", help="list the Govee lights nearby, nearest first")
    scan.add_argument("--timeout", type=float, default=SCAN_TIMEOUT, help="seconds to listen (default: %(default)s)")

    serve = commands.add_parser("serve", help="run the web app and REST API, without authentication")
    serve.add_argument(
        "--host",
        default="127.0.0.1",
        help="address to listen on (default: %(default)s, this computer only; 0.0.0.0 lets your network in)",
    )
    serve.add_argument("--port", type=int, default=8000, help="(default: %(default)s)")
    serve.add_argument(
        "--idle-timeout",
        type=float,
        help="seconds to stay connected to an unused light; longer responds faster but keeps the Govee app out",
    )

    serve.add_argument("--songs", default="songs", help="folder of music to play (default: ./%(default)s)")

    args = parser.parse_args(argv)
    if args.command == "scan":
        return _scan(args.timeout)
    return _serve(args.host, args.port, args.idle_timeout, args.songs)


if __name__ == "__main__":
    sys.exit(main())
