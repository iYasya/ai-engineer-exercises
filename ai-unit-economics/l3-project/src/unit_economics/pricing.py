"""Prices are explicit inputs: there are no defaults. Fill them from the provider pricing page."""

from __future__ import annotations

from pydantic import BaseModel

from unit_economics.models import LogEntry


class ModelPrice(BaseModel):
    """USD per million tokens."""

    input_per_mtok: float
    output_per_mtok: float
    cached_input_per_mtok: float  # cache reads
    cache_write_per_mtok: float  # cache writes (depends on the cache TTL you use)


class PriceTable(BaseModel):
    models: dict[str, ModelPrice]

    def scaled(self, factor: float) -> PriceTable:
        """A copy with every price multiplied by `factor` (for the +/-50% sensitivity)."""
        raise NotImplementedError

    def entry_cost(self, entry: LogEntry) -> float:
        """USD cost of one log entry: `cost_usd` if set, otherwise priced from tokens.

        Each token field is billed at its own rate: `input_tokens` at the input rate,
        `cached_input_tokens` at the cache-read rate, `cache_write_input_tokens` at the
        cache-write rate, `output_tokens` at the output rate (no field is part of another).
        Raises `KeyError` for an unknown model and `ValueError` if the entry has neither
        `cost_usd` nor a `model`.
        """
        raise NotImplementedError
