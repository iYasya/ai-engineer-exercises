"""Step 2b: an asynchronous online judge on sampled traces, plus the pass-rate report."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date
from typing import Protocol

from online_eval.config import judge_model
from online_eval.models import DailyPassRate, JudgeVerdict, TraceRecord
from online_eval.store import TraceStore


class Judge(Protocol):
    """A calibrated judge. `version` identifies prompt + model + calibration run."""

    version: str

    async def judge(self, trace: TraceRecord) -> JudgeVerdict: ...


class AnthropicJudge:
    """Judge backed by `anthropic.AsyncAnthropic` and a rubric calibrated on 50+ of your own
    labels, as in llm-as-judge. The model comes from `config.judge_model()` (`claude-haiku-5-5`:
    the daily job grades every sampled trace, a bulk role); call settings are in `config.py`.
    Tests use `FakeJudge`; the real one is only exercised by `live` tests."""

    def __init__(self, rubric: str, version: str, model: str | None = None) -> None:
        self.rubric = rubric
        self.version = version
        self.model = model or judge_model()

    async def judge(self, trace: TraceRecord) -> JudgeVerdict:
        """Ask the model for a structured verdict. Raises `ValueError` on an unparsable reply."""
        raise NotImplementedError


async def run_judge_job(
    store: TraceStore, judge: Judge, trace_ids: Sequence[str], max_concurrency: int = 8
) -> list[JudgeVerdict]:
    """Load the traces (`store.traces_by_id`), judge them concurrently (bounded by
    `max_concurrency`) and store the verdicts.

    Traces already judged by this `judge.version` are skipped. One failing judge call must not
    abort the job: that trace gets no verdict and the others are stored. Returns the new verdicts.
    """
    raise NotImplementedError


def daily_pass_rates(
    store: TraceStore, days: Sequence[date], judge_version: str
) -> list[DailyPassRate]:
    """Pass rate per (day, prompt_version) over traces judged by `judge_version`, sorted by day
    then version. Verdicts of other judge versions are ignored, so a re-judged trace is never
    counted twice. Groups with no verdicts are omitted (never divide by zero)."""
    raise NotImplementedError


def pass_rate_alerts(
    rates: Sequence[DailyPassRate], threshold: float, min_judged: int
) -> list[DailyPassRate]:
    """Rows whose pass rate is below `threshold`, ignoring groups with fewer than `min_judged`
    verdicts (too noisy to alert on)."""
    raise NotImplementedError
