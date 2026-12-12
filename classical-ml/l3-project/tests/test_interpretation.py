"""Test plan: criterion 4b, permutation importance of the top features."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_permutation_report_ranks_a_known_signal_feature_above_noise() -> None:
    pytest.skip(TODO)


def test_permutation_is_computed_on_validation_rows_not_train() -> None:
    pytest.skip(TODO)


def test_permutation_shuffles_raw_columns_so_onehot_columns_move_together() -> None:
    pytest.skip(TODO)


def test_permutation_report_is_deterministic_for_a_seed() -> None:
    pytest.skip(TODO)


def test_id_like_column_has_near_zero_permutation_importance() -> None:
    pytest.skip(TODO)


def test_top_ten_table_lists_ten_features_ranked_by_permutation_importance() -> None:
    """`report.top(10)` on held-out rows: at most 10 rows, most important first."""
    pytest.skip(TODO)
