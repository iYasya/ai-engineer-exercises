"""Turn Bitext customer-support exchanges into synthetic raw support logs.

Bitext (`bitext/Bitext-customer-support-llm-chatbot-training-dataset`) has no customers or
speaker turns, so the project's input is built here: a JSONL of 3,000+ exchanges becomes `RawLog`
rows with about 300 synthetic customers, Faker emails and phones in some messages, and planted
exact and near duplicates for the dedup and PII filters to find. Downloading Bitext is not done
here and never in the default test run: callers pass the rows in.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from sft_pipeline.models import RawLog


def bitext_to_raw_logs(
    rows: Sequence[Mapping[str, str]],
    n_customers: int,
    pii_share: float,
    dup_share: float,
    seed: int,
) -> list[RawLog]:
    """Build raw logs from Bitext rows (`instruction` = customer text, `response` = agent text).

    - Every row becomes one `RawLog` with `("customer", instruction)` and `("agent", response)`
      turns; some logs get extra turns so the speaker-merging and trailing-customer-turn rules of
      `logs_to_dialogues` have something to do.
    - Rows are spread over `n_customers` ids (`c0`...), so every customer has several logs.
    - A `pii_share` fraction of logs (0..1) gets a Faker email or phone number in a message; the
      planted values are what `pii_filter` must catch.
    - A `dup_share` fraction (0..1) of extra logs are planted copies of other logs: half exact,
      half near duplicates (a small edit), each with a new `ticket_id`.
    - Deterministic: the same rows and arguments with the same `seed` give identical output
      (seed Faker and the random generator; never use global state).

    Raises `ValueError` for `n_customers < 1`, shares outside 0..1 or empty `rows`. Does not
    mutate `rows`.
    """
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """`python -m sft_pipeline.make_logs BITEXT.jsonl OUT.jsonl --n-customers 300 --pii-share 0.1
    --dup-share 0.05 --seed 0`: read a Bitext JSONL (one `{"instruction": ..., "response": ...}`
    object per line), call `bitext_to_raw_logs` and write the `RawLog` rows as JSONL, the input of
    `sft-pipeline build`. Returns the exit code; nothing is downloaded here."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
