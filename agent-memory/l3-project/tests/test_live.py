"""Optional smoke test against the real Anthropic API (deselected by default)."""

import pytest

pytestmark = pytest.mark.live

TODO = "write this test"


def test_anthropic_chat_model_answers_a_simple_question() -> None:
    """`AnthropicChatModel` (default `claude-opus-5-5`) answers through the `ChatModel` seam."""
    pytest.skip(TODO)
