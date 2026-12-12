"""Test plan, criterion 1: classify -> RAG -> order check -> reply -> ticket."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_classify_returns_a_known_category() -> None:
    pytest.skip(TODO)


def test_unknown_category_from_the_model_becomes_other() -> None:
    pytest.skip(TODO)


def test_knowledge_base_loads_the_faq_markdown_files() -> None:
    """`KnowledgeBase.from_directory` on a tmp dir of `*.md` files."""
    pytest.skip(TODO)


def test_retrieve_puts_relevant_passages_in_state() -> None:
    pytest.skip(TODO)


def test_order_status_question_checks_the_order_and_answers() -> None:
    pytest.skip(TODO)


def test_customer_cannot_see_another_customers_order() -> None:
    pytest.skip(TODO)


def test_reply_without_grounding_admits_it_cannot_answer() -> None:
    pytest.skip(TODO)


def test_unresolved_issue_creates_exactly_one_ticket() -> None:
    pytest.skip(TODO)


def test_resolved_issue_creates_no_ticket() -> None:
    pytest.skip(TODO)


def test_route_is_a_pure_function_of_state() -> None:
    pytest.skip(TODO)
