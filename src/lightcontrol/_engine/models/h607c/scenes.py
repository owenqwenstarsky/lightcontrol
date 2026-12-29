"""Scenes it stores itself, or composes from an upload."""

from __future__ import annotations

from ..catalogue import SceneOperation
from ..scenes import SceneRoute

SCENES = SceneRoute(operations=frozenset({SceneOperation.PLAIN, SceneOperation.COMPOSE}))
