"""Routing across deployments of one alias, with platform-level fallback and cooldown.

Provider-level retries and backoff are the `llm-reliability` gateway's job and are not repeated
here: this layer decides *which deployment* serves the call and when to stop sending to one.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from enum import StrEnum
from typing import Protocol

from team_gateway.clock import Clock


class Strategy(StrEnum):
    SIMPLE_SHUFFLE = "simple-shuffle"
    LATENCY_BASED = "latency-based-routing"


@dataclass(frozen=True, slots=True)
class Deployment:
    """One concrete upstream (provider, region or account) behind a public alias."""

    deployment_id: str
    alias: str  # public model name callers use
    provider_model: str
    base_url: str
    api_key_ref: str  # name of the secret in the gateway's environment, never the secret
    weight: int = 1


@dataclass(frozen=True, slots=True)
class RoutingSettings:
    strategy: Strategy = Strategy.SIMPLE_SHUFFLE
    allowed_fails: int = 3  # failures within a window before cooldown
    cooldown_s: float = 30.0
    fail_window_s: float = 60.0


class NoHealthyDeployment(Exception):
    """Every deployment of the alias is cooling down or failed: HTTP 503."""


class Random(Protocol):
    def random(self) -> float: ...


class Router:
    def __init__(
        self,
        deployments: Sequence[Deployment],
        settings: RoutingSettings,
        clock: Clock,
        rng: Random,
    ) -> None:
        self._deployments = tuple(deployments)
        self._settings = settings
        self._clock = clock
        self._rng = rng

    def pick(self, alias: str, exclude: frozenset[str] = frozenset()) -> Deployment:
        """Choose a deployment of `alias` that is not cooling down and not in `exclude`.

        `simple-shuffle`: weighted random. `latency-based-routing`: lowest recent latency
        (use a moving average, give unmeasured deployments a chance). Raises `NoHealthyDeployment`.
        """
        raise NotImplementedError

    def report_success(self, deployment_id: str, latency_s: float) -> None:
        """Record latency and clear the failure count."""
        raise NotImplementedError

    def report_failure(self, deployment_id: str) -> None:
        """Count a failure; after `allowed_fails` in `fail_window_s`, cool down for `cooldown_s`.

        After the cooldown the deployment is eligible again (one probe; failing it re-cools).
        """
        raise NotImplementedError

    def cooling_down(self) -> frozenset[str]:
        """Deployment ids currently in cooldown (for the health endpoint)."""
        raise NotImplementedError
