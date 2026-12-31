"""The game's rules are in JavaScript, so their tests are too."""

from __future__ import annotations

import logging
import shutil
import subprocess
from pathlib import Path

import pytest

from lightcontrol.cli import _Quieter


@pytest.mark.skipif(shutil.which("node") is None, reason="needs Node.js")
def test_the_rules_of_the_game() -> None:
    ran = subprocess.run(
        ["node", "--test", Path(__file__).with_name("game.test.js")], capture_output=True, text=True, timeout=60
    )
    assert ran.returncode == 0, ran.stdout + ran.stderr


@pytest.mark.parametrize(
    ("method", "path", "status", "said"),
    [
        ("POST", "/lights/A/live", 204, False),
        ("POST", "/lights/A/live", 503, True),
        ("POST", "/lights/A/live/stop", 200, True),
        ("GET", "/lights", 200, True),
        ("POST", "/show/preview", 200, False),
        ("POST", "/show/preview/stop", 204, True),
    ],
)
def test_a_game_does_not_flood_the_servers_log(method: str, path: str, status: int, said: bool) -> None:
    line = logging.LogRecord("", 0, "", 0, '%s - "%s %s HTTP/%s" %d', ("1:2", method, path, "1.1", status), None)
    assert _Quieter().filter(line) is said
