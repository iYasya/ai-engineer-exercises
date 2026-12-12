"""Fixtures build a `DraftService` from the fakes; override pieces per test."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from reply_drafter.fakes import (
    KB,
    FakeGuardrail,
    FakeHelpdesk,
    FakeRetriever,
    InMemoryDraftStore,
    ScriptedDraftModel,
    Step,
)
from reply_drafter.service import DraftService


@pytest.fixture
def helpdesk() -> FakeHelpdesk:
    return FakeHelpdesk.seeded()


@pytest.fixture
def store() -> InMemoryDraftStore:
    return InMemoryDraftStore()


@pytest.fixture
def build_service(
    helpdesk: FakeHelpdesk, store: InMemoryDraftStore
) -> Callable[..., tuple[DraftService, ScriptedDraftModel]]:
    def build(
        *script: Step,
        empty_kb: bool = False,
        blocked_terms: tuple[str, ...] = (),
        timeout_seconds: float = 0.05,
    ) -> tuple[DraftService, ScriptedDraftModel]:
        model = ScriptedDraftModel(script)
        service = DraftService(
            retriever=FakeRetriever(() if empty_kb else KB),
            model=model,
            guardrail=FakeGuardrail(blocked_terms),
            helpdesk=helpdesk,
            store=store,
            timeout_seconds=timeout_seconds,
        )
        return service, model

    return build
