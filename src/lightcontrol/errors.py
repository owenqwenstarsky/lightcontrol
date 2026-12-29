"""Everything this package raises on purpose derives from LightError."""

from __future__ import annotations


class LightError(Exception):
    """Something went wrong while finding or controlling a light."""


class LightNotFoundError(LightError):
    """No matching light was seen nearby."""


class AmbiguousLightError(LightError):
    """More than one nearby light matches, so the address or full name is needed."""


class InvalidRequestError(LightError, ValueError):
    """The request is malformed, or this light cannot do it. Nothing was sent."""


class LightConnectionError(LightError):
    """Bluetooth is unavailable, or the light could not be reached or stopped answering."""


class CommandRejectedError(LightError):
    """The light received a command and refused it."""
