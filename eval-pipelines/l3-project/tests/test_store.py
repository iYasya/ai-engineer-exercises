"""Criterion 2: results stored with git sha and versions."""

import pytest

from tests.conftest import TODO


def test_save_and_load_roundtrip() -> None:
    pytest.skip(TODO)


def test_saved_json_contains_git_sha_and_all_versions() -> None:
    pytest.skip(TODO)


def test_save_refuses_to_overwrite_an_existing_run() -> None:
    pytest.skip(TODO)


def test_load_rejects_an_invalid_file() -> None:
    pytest.skip(TODO)


def test_file_trace_sink_round_trips_an_answer() -> None:
    pytest.skip(TODO)


def test_file_trace_sink_unknown_id_raises_key_error() -> None:
    pytest.skip(TODO)


def test_git_sha_prefers_github_sha_env() -> None:
    pytest.skip(TODO)


def test_git_sha_is_unknown_outside_a_repository() -> None:
    pytest.skip(TODO)
