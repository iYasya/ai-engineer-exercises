"""Test plan: HTTP layer with `httpx2.AsyncClient` + `ASGITransport` over `create_app`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


async def test_ask_returns_answer_with_citations() -> None:
    pytest.skip(TODO)


async def test_ask_blank_question_returns_422() -> None:
    pytest.skip(TODO)


async def test_ask_without_user_header_returns_401() -> None:
    pytest.skip(TODO)


async def test_ask_passes_groups_header_to_permission_filter() -> None:
    pytest.skip(TODO)


async def test_put_document_indexes_markdown_and_pdf() -> None:
    pytest.skip(TODO)


async def test_put_unsupported_media_type_returns_415() -> None:
    pytest.skip(TODO)


async def test_delete_document_returns_204_then_404() -> None:
    pytest.skip(TODO)
