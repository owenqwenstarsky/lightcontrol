"""Turn the ways people write colours into RGB."""

from __future__ import annotations

import re
from collections.abc import Sequence

from .errors import InvalidRequestError

type Rgb = tuple[int, int, int]
type Color = str | Sequence[int]

NAMED_COLORS: dict[str, Rgb] = {
    "red": (255, 0, 0),
    "orange": (255, 127, 0),
    "yellow": (255, 255, 0),
    "green": (0, 255, 0),
    "cyan": (0, 255, 255),
    "blue": (0, 0, 255),
    "purple": (128, 0, 255),
    "magenta": (255, 0, 255),
    "pink": (255, 105, 180),
    "white": (255, 255, 255),
}
_HEX = re.compile(r"#?([0-9a-f]{3}|[0-9a-f]{6})", re.IGNORECASE)


def parse_color(color: Color) -> Rgb:
    """Accept "#ff8800", "f80", a name such as "orange", or three numbers from 0 to 255."""
    if isinstance(color, str):
        text = color.strip().lower()
        if text in NAMED_COLORS:
            return NAMED_COLORS[text]
        if match := _HEX.fullmatch(text):
            digits = match[1] if len(match[1]) == 6 else "".join(digit * 2 for digit in match[1])
            red, green, blue = bytes.fromhex(digits)
            return red, green, blue
    elif len(color) == 3 and all(type(channel) is int and 0 <= channel <= 255 for channel in color):
        red, green, blue = color
        return red, green, blue
    names = ", ".join(NAMED_COLORS)
    raise InvalidRequestError(f"{color!r} is not a colour: use '#rrggbb', [red, green, blue], or one of {names}")


def to_hex(rgb: Rgb) -> str:
    return "#{:02x}{:02x}{:02x}".format(*rgb)
