"""Unit fixtures: repositories and storage replaced by autospecced mocks.

They are typed as `MagicMock`, so `.return_value` and `assert_awaited_once_with` type-check;
`cast` once when you pass one into a service.
"""

from __future__ import annotations

from unittest.mock import MagicMock, create_autospec

import pytest
from document_api.repositories.documents import DocumentRepository
from document_api.repositories.users import UserRepository
from document_api.storage import LocalFileStorage


@pytest.fixture
def user_repo() -> MagicMock:
    mock: MagicMock = create_autospec(UserRepository, instance=True)
    return mock


@pytest.fixture
def document_repo() -> MagicMock:
    mock: MagicMock = create_autospec(DocumentRepository, instance=True)
    return mock


@pytest.fixture
def storage() -> MagicMock:
    mock: MagicMock = create_autospec(LocalFileStorage, instance=True)
    return mock
