"""Test plan: each test is skipped until you write it."""

import pytest


def test_needs_at_least_eleven_entries() -> None:
    """Fewer than eleven entries (8 from Task 1 plus 3 solutions) yields an error finding."""
    pytest.skip("TODO")


def test_duplicate_ids_reported() -> None:
    """Two entries with the same id."""
    pytest.skip("TODO")


def test_missing_article_reported() -> None:
    """Every classification must cite the article that drives it."""
    pytest.skip("TODO")


def test_high_risk_requires_annex_iii_area() -> None:
    """High-risk without an area is an error; an area on a non-high-risk entry too."""
    pytest.skip("TODO")


def test_prohibited_entry_is_flagged() -> None:
    """A prohibited practice cannot be launched."""
    pytest.skip("TODO")


def test_obligations_need_date_and_source() -> None:
    """Each obligation has an application date and a source."""
    pytest.skip("TODO")


def test_valid_inventory_has_no_findings() -> None:
    """make_inventory() passes."""
    pytest.skip("TODO")


def test_load_pack_reads_json_and_rejects_bad_shape() -> None:
    """Round trip through load_pack; FileNotFoundError and ValidationError."""
    pytest.skip("TODO")
