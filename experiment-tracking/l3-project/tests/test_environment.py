"""Git state, data version and environment metadata."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_git_state_returns_head_commit_and_clean_flag() -> None:
    """Use the `repo` fixture."""
    pytest.skip(TODO)


def test_git_state_reports_dirty_tree_after_edit() -> None:
    """"""
    pytest.skip(TODO)


def test_git_state_outside_repository_raises() -> None:
    """"""
    pytest.skip(TODO)


def test_data_version_reads_md5_from_dvc_file() -> None:
    """Use `data_ref.dvc_file`."""
    pytest.skip(TODO)


def test_data_version_missing_file_raises() -> None:
    """"""
    pytest.skip(TODO)


def test_data_version_without_outs_hash_raises() -> None:
    """"""
    pytest.skip(TODO)


def test_file_sha256_matches_hashlib() -> None:
    """"""
    pytest.skip(TODO)


def test_collect_environment_includes_core_package_versions() -> None:
    """"""
    pytest.skip(TODO)


def test_collect_environment_is_json_serialisable_and_stable() -> None:
    """"""
    pytest.skip(TODO)
