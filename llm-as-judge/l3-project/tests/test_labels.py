"""Test plan for labels (criterion 1): replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_load_labels_reads_jsonl_into_examples() -> None:
    pytest.skip(TODO)


def test_load_labels_rejects_fewer_than_150_examples() -> None:
    pytest.skip(TODO)


def test_load_labels_rejects_duplicate_ids_and_names_the_bad_line() -> None:
    pytest.skip(TODO)


def test_load_labels_rejects_a_set_with_only_one_class() -> None:
    pytest.skip(TODO)


def test_split_is_deterministic_for_a_seed() -> None:
    pytest.skip(TODO)


def test_split_is_stratified_by_human_verdict() -> None:
    pytest.skip(TODO)


def test_split_has_no_overlap_between_few_shot_dev_and_test() -> None:
    pytest.skip(TODO)


def test_split_does_not_mutate_input_and_sets_split_field() -> None:
    pytest.skip(TODO)


def test_split_raises_when_a_split_would_miss_a_class() -> None:
    pytest.skip(TODO)


def test_labelling_guideline_exists_and_is_referenced_in_the_judge_system_prompt() -> None:
    """Deliverable check: the written guideline file is present and the judge prompt follows it."""
    pytest.skip(TODO)
