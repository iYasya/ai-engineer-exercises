"""The feature under eval. It stands in for "an existing LLM feature" — in a real project this is
your production code, imported rather than copied."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from ticket_evals.config import classifier_model
from ticket_evals.models import GoldenCase, Label, Run, TicketInput


class Classifier(Protocol):
    """A prompt+model pair that turns a ticket into raw text holding a JSON label."""

    name: str

    def classify(self, ticket: TicketInput) -> str: ...


class AnthropicClassifier:
    """Calls the Anthropic Messages API with a system prompt file. `live` tests only.

    The model id comes from `config.classifier_model()` (Haiku 5.5 by default: a bulk
    classification role); pass `model` to evaluate another one. Call settings (`max_tokens`,
    `output_config.effort`) come from `config`, with no `temperature`.
    """

    def __init__(self, name: str, system_prompt: str, model: str | None = None) -> None:
        self.name = name
        self.system_prompt = system_prompt
        self.model = model or classifier_model()

    def classify(self, ticket: TicketInput) -> str:
        """Return the model's text. Raises on API errors; never retries silently."""
        raise NotImplementedError


def parse_label(raw: str) -> Label | None:
    """Parse the model text into a `Label`; None when it is not valid JSON for a `Label`.
    Tolerate a ```json fence around the object, nothing more."""
    raise NotImplementedError


def run_classifier(
    classifier: Classifier, cases: Sequence[GoldenCase], dataset_version: str
) -> Run:
    """Run `classifier` on every case and collect one `Prediction` per case, in case order.

    An unparsable answer is not an error: it becomes `Prediction(label=None, raw=...)` so that
    the JSON-validity metric can count it. An exception from the classifier propagates.
    """
    raise NotImplementedError


def save_run(run: Run, path: str) -> None:
    """Write the run as JSON so that reports and comparisons never re-call the model."""
    raise NotImplementedError


def load_run(path: str) -> Run:
    raise NotImplementedError
