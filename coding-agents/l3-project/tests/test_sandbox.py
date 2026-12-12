"""Test plan: sandbox, secrets and network allowlist (project criterion 2)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_docker_args_drop_capabilities_and_use_read_only_root() -> None:
    pytest.skip(TODO)


def test_only_passthrough_env_is_forwarded_and_values_stay_off_the_command_line() -> None:
    pytest.skip(TODO)


def test_host_secrets_are_not_forwarded() -> None:
    pytest.skip(TODO)


def test_no_privileged_no_docker_socket_no_home_mount() -> None:
    pytest.skip(TODO)


def test_workdir_is_mounted_at_work() -> None:
    pytest.skip(TODO)


def test_original_repo_as_workdir_is_rejected() -> None:
    pytest.skip(TODO)


def test_egress_rules_list_only_allowed_hosts() -> None:
    pytest.skip(TODO)


def test_wildcard_egress_is_rejected() -> None:
    pytest.skip(TODO)


def test_disposable_copy_has_no_env_files_and_leaves_the_original_untouched() -> None:
    pytest.skip(TODO)


def test_missing_source_raises_file_not_found() -> None:
    pytest.skip(TODO)


def test_run_task_in_sandbox_sets_workdir_on_the_result() -> None:
    pytest.skip(TODO)


def test_fake_sandbox_timeout_surfaces_as_timeout_stop_reason() -> None:
    """`run_task_in_sandbox` with `FakeSandbox(hang=True)`."""
    pytest.skip(TODO)


def test_malformed_container_output_is_an_error_result() -> None:
    pytest.skip(TODO)
