"""Failure taxonomy for spike results."""

from __future__ import annotations

from collections.abc import Sequence
from enum import StrEnum

from discovery_dossier.models import LabelledExample, Prediction, RunResult


class FailureKind(StrEnum):
    """Starter taxonomy. Add or rename kinds after you read the real failures."""

    ABSTAINED = "abstained"
    API_ERROR = "api_error"
    OUT_OF_LABEL_SET = "out_of_label_set"
    CONFUSED_WITH_NEIGHBOUR = "confused_with_neighbour"
    AMBIGUOUS_INPUT = "ambiguous_input"
    LABEL_NOISE = "label_noise"
    OTHER = "other"


def classify_failure(
    example: LabelledExample, prediction: Prediction, labels: Sequence[str]
) -> FailureKind | None:
    """Return the kind of failure, or None when the prediction is correct.

    Order of the checks:
    1. `prediction.error` set -> API_ERROR.
    2. `label is None` and `raw_output` not in `labels` but not empty -> OUT_OF_LABEL_SET;
       `label is None` otherwise -> ABSTAINED.
    3. A wrong label: a manual review note on the example decides the judgement kinds, not
       guessing. `LabelledExample.note` equal to a `FailureKind` value (`"ambiguous_input"`,
       `"label_noise"`, ...) -> that kind; any other note or no note -> CONFUSED_WITH_NEIGHBOUR
       when the predicted label is in `labels`, else OTHER.
    """
    raise NotImplementedError


def failure_taxonomy(
    run: RunResult, examples: Sequence[LabelledExample], labels: Sequence[str]
) -> dict[FailureKind, list[str]]:
    """Group failed example ids by kind. Correct predictions appear nowhere.

    Every key is present in the result, with an empty list when there are no failures of that kind.
    """
    raise NotImplementedError
