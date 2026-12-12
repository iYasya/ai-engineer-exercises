"""Test plan: the synthetic data (a scripted `LlmClient` answers, no network)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_committed_data_has_at_least_20_policies_and_30_claim_cases() -> None:
    """`load_policies` and `load_claims` over your files."""
    pytest.skip(TODO)


def test_every_claim_references_an_existing_policy_and_ids_are_unique() -> None:
    pytest.skip(TODO)


def test_generators_parse_scripted_model_output_and_reject_duplicates() -> None:
    """Use `ScriptedLlm`; malformed or duplicate items raise `ValueError`."""
    pytest.skip(TODO)


def test_generators_use_the_haiku_model_from_config() -> None:
    """The adapter you pass in is built with `SYNTHETIC_MODEL`, not the answer model."""
    pytest.skip(TODO)
