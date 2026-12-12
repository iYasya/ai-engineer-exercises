"""Test plan for `poc_scoping.extractor`. Every test is skipped until you write it."""

from __future__ import annotations

import pytest


@pytest.mark.live
def test_claude_extractor_returns_parsed_order_live() -> None:
    """Smoke test of the shipped `ClaudeOrderExtractor` on one email; needs ANTHROPIC_API_KEY."""
    pytest.skip("TODO")
