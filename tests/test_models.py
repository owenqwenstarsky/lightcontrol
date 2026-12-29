"""Every supported model still builds its commands."""

from __future__ import annotations

import pytest

from lightcontrol import SUPPORTED_MODELS, InvalidRequestError
from lightcontrol._engine.models.registry import MODELS
from lightcontrol._engine.models.vocab import Capability
from lightcontrol._engine.runtime import intents
from lightcontrol.colors import parse_color, to_hex


@pytest.mark.parametrize("sku", SUPPORTED_MODELS)
def test_every_model_builds_its_basic_commands(sku: str) -> None:
    needs = {
        intents.Power(True): Capability.POWER,
        intents.Brightness(50): Capability.BRIGHTNESS,
        intents.Colour((255, 136, 0)): Capability.RGB,
        intents.ColourTemp(4000): Capability.COLOUR_TEMP,
    }
    for model in MODELS[sku].variants:
        for intent, capability in needs.items():
            if capability in model.capabilities:
                assert intents.frames(model, intent), (sku, intent)


@pytest.mark.parametrize("color", ["#ff8800", "FF8800", "#f80", (255, 136, 0), [255, 136, 0]])
def test_colors(color) -> None:
    assert to_hex(parse_color(color)) == "#ff8800"


@pytest.mark.parametrize("color", ["", "#ff88", "orangish", (255, 0), (256, 0, 0), (1.0, 0, 0), (True, 0, 0)])
def test_not_colors(color) -> None:
    with pytest.raises(InvalidRequestError, match="not a colour"):
        parse_color(color)
