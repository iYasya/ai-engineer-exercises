"""The systems being compared: a non-AI baseline and one or more models."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from anthropic import AsyncAnthropic

from discovery_dossier.config import CHEAP_MODEL
from discovery_dossier.models import LabelledExample, Prediction, RunResult

# Keyword rules for the Bitext customer-support categories, UPPERCASE as in the dataset.
# Cancelling an order is `ORDER` (intent `cancel_order`), not `CANCEL` (cancellation fees).
# A starting point: extend it after reading the misses. Label -> lowercase keywords.
SEED_RULES: dict[str, list[str]] = {
    "ORDER": ["cancel my order", "cancel the order", "change my order"],
    "REFUND": ["refund", "money back"],
    "INVOICE": ["invoice", "receipt"],
    "PAYMENT": ["payment", "card", "charge"],
    "SHIPPING": ["shipping address", "shipping"],
    "ACCOUNT": ["log in", "login", "password", "account"],
}


class Categoriser(Protocol):
    """Anything that can answer one example. Baseline and models share this interface."""

    name: str

    async def predict(self, example: LabelledExample) -> Prediction: ...


class RulesBaseline:
    """Non-AI baseline: keyword rules (or search). Built from your own rule table."""

    name = "rules"

    def __init__(self, rules: dict[str, list[str]]) -> None:
        """`rules` maps label -> lowercase keywords. First matching label (dict order) wins."""
        self.rules = rules

    async def predict(self, example: LabelledExample) -> Prediction:
        """Return the first matching label, or `label=None` (abstain) if nothing matches.

        Matching is case-insensitive. `latency_s` is the measured time, tokens are 0.
        """
        raise NotImplementedError


class ModelCategoriser:
    """One prompt on one model through the Messages API."""

    def __init__(
        self,
        client: AsyncAnthropic,
        *,
        prompt: str,
        labels: Sequence[str],
        model: str = CHEAP_MODEL,
    ) -> None:
        self.client = client
        self.prompt = prompt
        self.labels = list(labels)
        self.model = model
        self.name = model

    async def predict(self, example: LabelledExample) -> Prediction:
        """Ask the model for one label from `labels`.

        Records latency and token usage. An answer outside `labels` is kept in `raw_output`
        with `label=None`. An API failure becomes a `Prediction` with `error` set instead of
        raising, so one bad call does not abort a whole run.

        Model ids come from `config` (`CHEAP_MODEL` default, `STRONG_MODEL` for the second system
        of the spike). Both are Claude 5.5 models: no `temperature` (a non-default value is
        rejected with 400) and adaptive thinking is on by default and counts toward `max_tokens`.
        On `claude-opus-5-5` thinking cannot be disabled: use ~16000 `max_tokens` and
        `output_config={"effort": ...}`; on `claude-haiku-5-5` (a bulk classifier, `effort` "low")
        a few thousand is enough. Forced `tool_choice` is rejected on Opus: get the label with
        `messages.parse(output_format=...)`. Thinking tokens are billed as output, so they belong
        in `output_tokens`.
        """
        raise NotImplementedError


class ScriptedCategoriser:
    """Working fake: answers from a fixed `{example_id: label}` map, with fixed latency/tokens."""

    def __init__(
        self,
        name: str,
        answers: dict[str, str | None],
        *,
        latency_s: float = 0.5,
        input_tokens: int = 100,
        output_tokens: int = 5,
    ) -> None:
        self.name = name
        self._answers = answers
        self._latency_s = latency_s
        self._input_tokens = input_tokens
        self._output_tokens = output_tokens

    async def predict(self, example: LabelledExample) -> Prediction:
        label = self._answers.get(example.id)
        return Prediction(
            example_id=example.id,
            label=label,
            latency_s=self._latency_s,
            input_tokens=self._input_tokens,
            output_tokens=self._output_tokens,
            raw_output=label or "",
        )


async def run_system(
    system: Categoriser, examples: Sequence[LabelledExample], *, concurrency: int = 4
) -> RunResult:
    """Run `system` over every example, at most `concurrency` at a time.

    Predictions keep the order of `examples`. Every example gets exactly one prediction.
    """
    raise NotImplementedError
