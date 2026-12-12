"""Long-term fact extraction with a scripted model."""

import pytest

TODO = "write this test"


def test_extract_parses_model_json_into_facts() -> None:
    """Keys, values, kinds and importance."""
    pytest.skip(TODO)


def test_extract_rejects_malformed_json_with_value_error() -> None:
    """Not JSON, and JSON of the wrong shape."""
    pytest.skip(TODO)


def test_extract_on_empty_history_does_not_call_the_model() -> None:
    """The scripted model records zero calls."""
    pytest.skip(TODO)


def test_changed_preference_gets_the_same_key() -> None:
    """Two sessions with different seat preferences yield one key."""
    pytest.skip(TODO)
