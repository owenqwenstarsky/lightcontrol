"""The controller drives two outputs and counts the lights and sections on each."""

from __future__ import annotations

from typing import Any

from ..status import SectionsToRead


def _on_both(count: Any) -> int:
    return int(count.first_sections + count.second_sections)


SECTIONS_TO_READ = SectionsToRead(_on_both, otherwise=10)
