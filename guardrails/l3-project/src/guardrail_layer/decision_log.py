"""Decision log: every rail decision is recorded."""

from __future__ import annotations

from typing import Protocol

from guardrail_layer.models import Decision


class DecisionLog(Protocol):
    def record(self, decision: Decision) -> None: ...


class LoggingDecisionLog:
    """Writes one structured log line per decision with the rail name, score, verdict and
    latency (stdlib `logging`, JSON message)."""

    def record(self, decision: Decision) -> None:
        raise NotImplementedError
