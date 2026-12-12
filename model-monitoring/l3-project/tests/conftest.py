"""Fixtures: a fixed clock, seeded frames and working fakes. Nothing touches the network."""

from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, datetime

import pandas as pd
import pytest

from model_monitor.alerts import RecordingRetrain, RecordingWebhook
from model_monitor.models import FeatureSpec
from model_monitor.simulate import make_frame
from model_monitor.store import InMemoryStore

NOW = datetime(2026, 3, 2, 12, 0, tzinfo=UTC)


@pytest.fixture
def clock() -> Callable[[], datetime]:
    return lambda: NOW


@pytest.fixture
def store() -> InMemoryStore:
    return InMemoryStore()


@pytest.fixture
def webhook() -> RecordingWebhook:
    return RecordingWebhook()


@pytest.fixture
def retrain() -> RecordingRetrain:
    return RecordingRetrain()


@pytest.fixture
def reference() -> pd.DataFrame:
    return make_frame(5_000, seed=1)


@pytest.fixture
def specs() -> list[FeatureSpec]:
    return [
        FeatureSpec("tenure_months", "numeric", min_value=0, max_value=600),
        FeatureSpec("monthly_spend", "numeric", max_null_rate=0.01, min_value=0),
        FeatureSpec("plan", "categorical", allowed_values=frozenset({"basic", "plus", "pro"})),
    ]
