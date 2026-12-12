"""Task data: an email in, the extracted fields out as JSON."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from pydantic import BaseModel, ConfigDict

# Field name -> value. Values are strings or null, so "absent" is distinguishable from "".
Fields = dict[str, str | None]


class Example(BaseModel):
    """One labelled example (one line of a JSONL file)."""

    model_config = ConfigDict(frozen=True)

    id: str
    email: str
    fields: Fields


def load_examples(path: Path) -> list[Example]:
    """Read a JSONL file of `Example`. Blank lines are skipped.

    Raises `FileNotFoundError`, and `ValueError` naming the 1-based line number of a bad line.
    """
    raise NotImplementedError


def build_prompt(email: str, shots: Sequence[Example] = ()) -> str:
    """The extraction prompt: instructions, `shots` as few-shot examples, then `email`.

    The tuned model and the prompted base model must receive the same instructions, so the
    comparison measures tuning and not prompt wording. Few-shot examples are only for the base
    model and the API model; the tuned model gets `shots=()`.
    """
    raise NotImplementedError


def to_sft_record(example: Example) -> dict[str, list[dict[str, str]]]:
    """Convert to a TRL conversational record: `{"messages": [user, assistant]}`.

    The assistant message is the canonical JSON of `example.fields` (sorted keys, no extra
    whitespace) so the loss is computed on exactly what inference must produce.
    """
    raise NotImplementedError
