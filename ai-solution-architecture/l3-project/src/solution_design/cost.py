"""Cost estimate at expected and 3x load, and the provisioned vs pay-as-you-go break-even.

Prices are inputs: take them from the provider's current price page and record the date.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PriceTable:
    """USD prices you fill in from a provider price page (no defaults on purpose)."""

    input_per_mtok: float
    output_per_mtok: float
    cached_input_per_mtok: float
    provisioned_unit_per_hour: float
    provisioned_unit_tpm: float
    fixed_monthly: float
    """Everything that does not scale with tokens: vector store, gateway, logging, and so on."""


@dataclass(frozen=True)
class TrafficProfile:
    requests_per_day: float
    input_tokens_per_request: float
    output_tokens_per_request: float
    cache_hit_ratio: float
    """Share of input tokens served from the prompt cache, 0..1."""
    avg_tpm: float
    peak_tpm: float
    active_hours_per_day: float
    days_per_month: float = 30.0


@dataclass(frozen=True)
class CostEstimate:
    load_multiplier: float
    input_usd: float
    output_usd: float
    fixed_usd: float
    total_usd: float


@dataclass(frozen=True)
class CapacityPlan:
    units: int
    monthly_usd: float
    """Cost of the provisioned units that cover `peak_tpm`, running 24x7 (state any assumption
    about the billing period in your README)."""
    overflow_tpm: float
    """Peak TPM above the reserved capacity; 0 when the units cover the peak."""


def estimate_monthly_cost(
    profile: TrafficProfile, prices: PriceTable, load_multiplier: float = 1.0
) -> CostEstimate:
    """Pay-as-you-go monthly cost, traffic scaled by `load_multiplier` (1.0 = expected, 3.0 = 3x).

    Token volume scales with the multiplier; `fixed_monthly` does not. Cached input tokens are
    charged at `cached_input_per_mtok`, the rest at `input_per_mtok`. `total_usd` is the sum of
    the parts. Raises `ValueError` for a negative price/traffic value, a multiplier <= 0 or a
    cache_hit_ratio outside 0..1.
    """
    raise NotImplementedError


def plan_provisioned(
    profile: TrafficProfile, prices: PriceTable, load_multiplier: float = 1.0
) -> CapacityPlan:
    """Provisioned-throughput plan sized to the scaled peak TPM.

    units = ceil(scaled peak_tpm / provisioned_unit_tpm); monthly_usd covers those units for
    24 hours x days_per_month. Raises `ValueError` under the same input rules as
    `estimate_monthly_cost`.
    """
    raise NotImplementedError


def breakeven_tpm(prices: PriceTable, input_share: float) -> float:
    """Sustained TPM at which one provisioned unit costs the same per month as pay-as-you-go.

    `input_share` (0..1) is the share of input tokens in the traffic; the blended pay-as-you-go
    price per token follows from it. Returns the tokens per minute that, over a 30-day month of
    continuous traffic, cost as much as one unit. Raises `ValueError` if the blended price is 0
    or `input_share` is outside 0..1.
    """
    raise NotImplementedError
