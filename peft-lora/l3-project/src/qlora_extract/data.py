"""Task data: a Bitext support ticket in, the extracted fields out as JSON."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path

from pydantic import BaseModel, ConfigDict

# Field name -> value. Values are strings or null, so "absent" is distinguishable from "".
Fields = dict[str, str | None]


class Example(BaseModel):
    """One labelled example (one line of a JSONL file)."""

    model_config = ConfigDict(frozen=True)

    id: str
    ticket: str  # the ticket text, `{{...}}` placeholders already filled
    fields: Fields


def build_examples_from_bitext(rows: Sequence[Mapping[str, str]], seed: int) -> list[Example]:
    """Turn Bitext customer-support rows (`instruction`, `category`, `intent`) into examples.

    Every `{{Placeholder}}` in `instruction` (for example `{{Order Number}}`) is replaced with a
    Faker value of a fitting kind; the filled value is recorded as a gold field under the
    snake_case placeholder name (`order_number`). Gold `fields` are `category`, `intent` and every
    filled placeholder; the same placeholder repeated in one ticket gets one value. A ticket with
    no placeholder still yields `category` and `intent`. Deterministic: the same rows and `seed`
    give the same examples (seed a local `Faker`, never global state); `Example.id` is the row
    index. Raises `ValueError` for a row missing `instruction`, `category` or `intent`.

    This is the project's data step: the dataset itself is built with the `fine-tuning-data`
    pipeline (2,000+ train and 200+ held-out examples) and downloaded outside the default tests.
    """
    raise NotImplementedError


def load_examples(path: Path) -> list[Example]:
    """Read a JSONL file of `Example`. Blank lines are skipped.

    Raises `FileNotFoundError`, and `ValueError` naming the 1-based line number of a bad line.
    """
    raise NotImplementedError


def build_prompt(ticket: str, shots: Sequence[Example] = ()) -> str:
    """The extraction prompt: instructions, `shots` as few-shot examples, then `ticket`.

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
