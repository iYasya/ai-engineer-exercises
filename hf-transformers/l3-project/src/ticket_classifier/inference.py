"""Batch inference that loads the model at a pinned revision."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Protocol

from ticket_classifier.hub import HubClient
from ticket_classifier.models import Prediction


class SequenceClassifier(Protocol):
    """Minimal model + tokenizer pair (so tests can inject a deterministic fake).

    `predict_proba` tokenizes `texts` with padding and truncation as a single batch and
    returns one probability row per text (rows sum to 1, columns follow the label order).
    """

    def predict_proba(self, texts: Sequence[str]) -> list[list[float]]: ...


class HfSequenceClassifier:
    """The real `SequenceClassifier`: `AutoTokenizer` + `AutoModelForSequenceClassification`
    loaded from a local folder (the pinned snapshot), imported lazily (`ml` extra).

    `predict_proba` tokenizes with `padding=True` (right padding, the encoder default),
    `truncation=True, max_length=max_length`, runs one forward pass under `torch.inference_mode()`
    in eval mode with the `attention_mask`, and applies softmax over the logits. Used by `heavy`
    tests.
    """

    def __init__(self, model_dir: Path, *, max_length: int, device: str = "cpu") -> None:
        raise NotImplementedError

    def predict_proba(self, texts: Sequence[str]) -> list[list[float]]:
        raise NotImplementedError


class TicketClassifier:
    """Classifies tickets in batches."""

    def __init__(self, backend: SequenceClassifier, labels: Sequence[str]) -> None:
        raise NotImplementedError

    @classmethod
    def from_hub(
        cls,
        hub: HubClient,
        repo_id: str,
        revision: str,
        labels: Sequence[str],
        *,
        max_length: int,
        load_backend: Callable[[Path], SequenceClassifier] | None = None,
    ) -> TicketClassifier:
        """Download at exactly `revision` and build the backend from the downloaded folder:
        `load_backend(folder)` when given (tests pass one returning a fake, so the default run
        needs no torch), otherwise `HfSequenceClassifier(folder, max_length=max_length)`.

        A non-commit revision such as `main` -> `ValueError`; never fall back to the default
        branch.
        """
        raise NotImplementedError

    def predict(self, texts: Sequence[str]) -> list[Prediction]:
        """One `Prediction` per text, in input order, from one batched forward pass.

        Empty input -> empty list. A text must not influence another's result through padding.
        """
        raise NotImplementedError
