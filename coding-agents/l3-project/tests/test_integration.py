"""Needs Docker or a live API; deselected by default (`-m integration` / `-m live`)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.integration
def test_container_cannot_see_host_env_or_reach_other_hosts() -> None:
    """Run `env` and `curl example.com` inside the real sandbox image."""
    pytest.skip(TODO)


@pytest.mark.live
def test_agent_fixes_a_failing_test_against_the_real_sdk() -> None:
    """One real `query()` run on a tiny repo with `max_budget_usd` set low."""
    pytest.skip(TODO)
