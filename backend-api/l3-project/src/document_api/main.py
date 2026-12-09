"""Application factory. Run with `uvicorn document_api.main:create_app --factory`."""

from __future__ import annotations

from fastapi import FastAPI

from document_api.config import Settings


def create_app(settings: Settings | None = None) -> FastAPI:
    """Build the app:

    - creates the engine and sessionmaker and stores them, the settings and the storage on
      `app.state` (here, not in `lifespan`: `ASGITransport` in tests does not run lifespan);
    - `lifespan` disposes the engine on shutdown;
    - adds `request_id_middleware`, the exception handlers and the routers;
    - sets the OpenAPI title, version and tags.
    """
    raise NotImplementedError
