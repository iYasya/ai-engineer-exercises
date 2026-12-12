"""HTTP layer (FastAPI). Multipart upload: `photo`, `mask`, JSON `request` (SceneRequest)."""

from __future__ import annotations

from fastapi import FastAPI

from scene_studio.service import SceneService


def create_app(service: SceneService) -> FastAPI:
    """Routes: POST /scenes -> 200 PNG with `X-Image-Id`; 422 invalid input; 451 when blocked by
    the safety gate (body names the category, not the prompt). GET /scenes/{id}/record -> the
    GenerationRecord, 404 when unknown."""
    raise NotImplementedError
