"""Per-route configuration of rails."""

from __future__ import annotations

from pydantic import BaseModel, Field

from guardrail_layer.models import FailMode


class RailConfig(BaseModel):
    """How one rail is used on a route."""

    rail: str  # name of a registered rail
    threshold: float = Field(ge=0.0, le=1.0)  # score >= threshold blocks
    timeout_s: float = Field(gt=0.0)
    fail_mode: FailMode  # no default: every rail must choose explicitly


class RouteConfig(BaseModel):
    input_rails: list[RailConfig] = Field(default_factory=list)
    output_rails: list[RailConfig] = Field(default_factory=list)


class LayerConfig(BaseModel):
    """Route name -> its rails. Unknown routes are an error, not an implicit allow."""

    routes: dict[str, RouteConfig]


def load_config(path: str) -> LayerConfig:
    """Load and validate a JSON config file into `LayerConfig`.

    Raises `ValueError` when a rail is listed twice on the same route (whether a named rail is
    registered is checked by `GuardrailMiddleware`, not here).
    """
    raise NotImplementedError
