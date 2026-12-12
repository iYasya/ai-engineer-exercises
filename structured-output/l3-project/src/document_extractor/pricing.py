"""Request cost from token usage. Implement `cost`."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True, slots=True)
class ModelPrice:
    input_per_mtok: Decimal  # USD per 1M input tokens
    output_per_mtok: Decimal  # USD per 1M output tokens


PRICES: dict[str, ModelPrice] = {
    # Keyed by the model id in config.py: add a row when you change the model.
    "claude-opus-5-5": ModelPrice(input_per_mtok=Decimal("4"), output_per_mtok=Decimal("20")),
}


def cost(model: str, input_tokens: int, output_tokens: int) -> Decimal:
    """USD cost of one request; `KeyError` for a model with no price."""
    raise NotImplementedError
