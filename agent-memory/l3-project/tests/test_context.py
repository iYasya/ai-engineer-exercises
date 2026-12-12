"""Criterion 2: 10 x 50-turn dialogues stay within 4,000 tokens and keep early facts."""

import pytest

TODO = "write this test"


def test_short_history_is_returned_unchanged() -> None:
    """Under the budget nothing is summarised."""
    pytest.skip(TODO)


def test_truncate_never_exceeds_budget_and_keeps_system() -> None:
    """The baseline policy."""
    pytest.skip(TODO)


def test_summarize_keeps_system_and_last_k_turns_verbatim() -> None:
    """Older turns become one summary message after system."""
    pytest.skip(TODO)


def test_summary_is_cumulative_and_receives_the_previous_summary() -> None:
    """The second compaction folds the first summary in; check what the summarizer was given."""
    pytest.skip(TODO)


def test_context_of_ten_50_turn_dialogues_is_within_budget() -> None:
    """For variant in range(10): long_dialogue(50, variant) and the budget fixture (4,000 tokens,
    last 6 turns); system + running summary + last 6 turns, the summary counts too."""
    pytest.skip(TODO)


def test_early_facts_survive_in_the_summary_but_not_in_truncation() -> None:
    """Scripted summarizer mentions the destination; truncation has lost it. Ask about the fact
    from the first 5 turns at the end of each of the 10 dialogues."""
    pytest.skip(TODO)


def test_comparison_counts_correct_answers_out_of_10_and_average_input_tokens_per_call() -> None:
    """The numbers for the README table: summary vs truncation, correct out of 10, average input
    tokens per call (word counter in tests, `usage.input_tokens` in the live run)."""
    pytest.skip(TODO)


def test_clear_tool_results_replaces_old_results_with_stubs() -> None:
    """Stub format names the tool and the size."""
    pytest.skip(TODO)


def test_clear_tool_results_keeps_recent_results_and_does_not_mutate_input() -> None:
    """The last keep_last messages stay verbatim."""
    pytest.skip(TODO)


def test_clearing_saves_tokens_over_a_30_step_run() -> None:
    """Measure and assert the saving with the word counter."""
    pytest.skip(TODO)
