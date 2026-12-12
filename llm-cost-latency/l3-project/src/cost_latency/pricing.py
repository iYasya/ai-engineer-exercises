"""Price config and cost calculation."""

from __future__ import annotations

from pydantic import BaseModel

from cost_latency.models import TokenUsage


class ModelPrice(BaseModel):
    """USD per 1M tokens, each rate copied from the pricing page for that model.

    Cache rates are explicit, not a fixed multiple of input: the cache-read share differs by
    model (e.g. $0.20 reads on $4 input for `claude-opus-5-5`), and a 1-hour TTL write costs
    more than a 5-minute one. Some models also have a higher rate above a prompt-size tier
    (Haiku 5.5 above 100K tokens): note it if your documents get that long.
    """

    input_per_mtok: float
    output_per_mtok: float
    cache_write_per_mtok: float  # 5-minute TTL write
    cache_read_per_mtok: float


class PriceTable(BaseModel):
    """Prices by model id. Fill it from the provider's pricing page; do not hard-code in logic."""

    prices: dict[str, ModelPrice]

    def cost(self, model: str, usage: TokenUsage) -> float:
        """USD cost of one call. Input tokens in `usage.input_tokens` are the uncached ones.

        Raises `KeyError` for an unknown model: silently costing it at 0 hides spend.
        """
        raise NotImplementedError

    def cost_without_cache(self, model: str, usage: TokenUsage) -> float:
        """What the same call would have cost if every input token were billed as plain input.

        Used by the savings accounting.
        """
        raise NotImplementedError
