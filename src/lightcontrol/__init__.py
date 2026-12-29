"""Control Govee lights directly over Bluetooth."""

from .bluetooth import SUPPORTED_MODELS, FoundLight, discover
from .errors import (
    AmbiguousLightError,
    CommandRejectedError,
    InvalidRequestError,
    LightConnectionError,
    LightError,
    LightNotFoundError,
)
from .light import Light, LightState, SceneSpeed, SegmentState
from .live import Live
from .patterns import Painting, Pattern

__all__ = [
    "SUPPORTED_MODELS",
    "AmbiguousLightError",
    "CommandRejectedError",
    "FoundLight",
    "InvalidRequestError",
    "Light",
    "LightConnectionError",
    "LightError",
    "LightNotFoundError",
    "LightState",
    "Live",
    "Painting",
    "Pattern",
    "SceneSpeed",
    "SegmentState",
    "discover",
]
