"""Step 4: alert rules, webhook delivery and the retraining trigger."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date
from typing import Protocol

from model_monitor.models import Alert, DriftMetric
from model_monitor.store import MonitoringStore


@dataclass(frozen=True)
class DriftRule:
    """Fire when `metric` of any monitored feature exceeds `threshold` on `consecutive_days`
    consecutive days (default: PSI > 0.25 three days in a row)."""

    name: str = "psi-high"
    metric: str = "psi"
    threshold: float = 0.25
    consecutive_days: int = 3


class WebhookSender(Protocol):
    def send(self, alert: Alert) -> None:
        """Deliver the alert. Raises `WebhookError` on failure."""
        ...


class WebhookError(Exception):
    pass


class RetrainTrigger(Protocol):
    def trigger(self, model_version: str, reason: str) -> None: ...


class RecordingWebhook:
    """Working fake: records alerts instead of calling a URL."""

    def __init__(self) -> None:
        self.sent: list[Alert] = []

    def send(self, alert: Alert) -> None:
        self.sent.append(alert)


class RecordingRetrain:
    """Working fake: records retraining requests instead of starting a pipeline."""

    def __init__(self) -> None:
        self.calls: list[tuple[str, str]] = []

    def trigger(self, model_version: str, reason: str) -> None:
        self.calls.append((model_version, reason))


class HttpWebhookSender:
    """Real `WebhookSender`: POSTs the alert as JSON to `url` with the standard library
    (`urllib.request`), with `timeout_seconds`. Any non-2xx status or network error raises
    `WebhookError`. Never called by the default tests."""

    def __init__(self, url: str, timeout_seconds: float = 10.0) -> None:
        self.url = url
        self.timeout_seconds = timeout_seconds

    def send(self, alert: Alert) -> None:
        raise NotImplementedError


class CommandRetrainTrigger:
    """Real `RetrainTrigger`: starts the retraining pipeline (e.g. the ml-pipelines CLI) as a
    subprocess `[*command, "--model-version", model_version, "--reason", reason]` without a
    shell and does not wait for it."""

    def __init__(self, command: Sequence[str]) -> None:
        self.command = tuple(command)

    def trigger(self, model_version: str, reason: str) -> None:
        raise NotImplementedError


def evaluate_rule(
    rule: DriftRule, model_version: str, feature: str, history: Sequence[DriftMetric], today: date
) -> Alert | None:
    """`history` is ordered by day. Fire only when the last `consecutive_days` calendar days
    ending `today` are all present and above the threshold (a gap breaks the streak)."""
    raise NotImplementedError


class AlertService:
    def __init__(
        self,
        store: MonitoringStore,
        webhook: WebhookSender,
        retrain: RetrainTrigger,
        rules: Sequence[DriftRule],
    ) -> None:
        self.store = store
        self.webhook = webhook
        self.retrain = retrain
        self.rules = rules

    def run(self, today: date, model_version: str, features: Sequence[str]) -> list[Alert]:
        """Evaluate every rule on every feature using stored history, save each new alert,
        send it, and call the retrain trigger once per model version. The same alert is not
        sent twice for the same day (idempotent reruns). A `WebhookError` is recorded
        (the alert stays saved) and does not skip the retrain trigger."""
        raise NotImplementedError
