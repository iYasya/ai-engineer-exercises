"""Settings and the price table (loaded from `infra/prices.yaml`)."""

from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel, Field


class ModelPrice(BaseModel, frozen=True):
    """USD per one million tokens."""

    input_per_mtok: float = Field(ge=0)
    output_per_mtok: float = Field(ge=0)


class PriceConfig(BaseModel, frozen=True):
    models: dict[str, ModelPrice]

    @classmethod
    def from_yaml(cls, path: Path) -> PriceConfig:
        """Parse the YAML price file. Raise `ValueError` on an unknown shape."""
        raise NotImplementedError

    def cost_usd(self, model: str, input_tokens: int, output_tokens: int) -> float:
        """Cost of one call. Raise `KeyError` for a model with no price (never guess a price)."""
        raise NotImplementedError


class Settings(BaseModel, frozen=True):
    service_name: str = "llm-app"
    environment: str = "staging"  # "staging" | "production"
    otlp_endpoint: str = "http://otel-collector:4317"
    # Prompt and response text on spans. Off by default; the app may only turn it on when
    # `environment == "staging"`, in production the Collector masks content as a second line.
    capture_content: bool = False
