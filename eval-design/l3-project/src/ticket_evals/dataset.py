"""Golden set loading and validation."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

from ticket_evals.models import GoldenSet, Trace

MIN_CASES = 150
MIN_EDGE_CASES = 15
EDGE_SOURCE = "edge"
BITEXT_SOURCE = "bitext"


def load_golden_set(path: Path) -> GoldenSet:
    """Read a JSONL golden set. The version comes from the file name (`golden_v2.jsonl` -> `v2`).

    Raises `ValueError` naming the file and line for a malformed row, a duplicate `id`, or a
    file name without a version. Blank lines are skipped.
    """
    raise NotImplementedError


def load_traces(path: Path) -> list[Trace]:
    """Read `eval/traces.jsonl`; same error rules as `load_golden_set`."""
    raise NotImplementedError


def validate_golden_set(
    golden: GoldenSet, min_cases: int = MIN_CASES, min_edge_cases: int = MIN_EDGE_CASES
) -> list[str]:
    """Return human-readable problems; an empty list means the set is acceptable.

    Checks: at least `min_cases` cases, at least `min_edge_cases` with `tags.source ==
    EDGE_SOURCE`, at least one `bitext` case, every category of the taxonomy present,
    and no near-duplicate inputs (same normalised text).
    """
    raise NotImplementedError


def tag_counts(golden: GoldenSet, key: str) -> Counter[str]:
    """How many cases per value of one tag (`segment`, `difficulty` or `source`).
    Raises `KeyError` for an unknown tag."""
    raise NotImplementedError


def leaked_into_prompt(golden: GoldenSet, prompt_text: str) -> list[str]:
    """Ids of cases whose ticket text appears verbatim in `prompt_text` (few-shot examples
    copied from the eval set make the score meaningless; the golden set must hold Bitext tickets
    that are not in the prompt)."""
    raise NotImplementedError
