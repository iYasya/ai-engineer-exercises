"""Fixtures. Tests never call a real model: `GullibleModel` is an offline stand-in for an
undefended LLM, `FakeWorkspace` records side effects, `ScriptedConfirmer` plays the user."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from secure_assistant.assistant import Assistant, Defences
from secure_assistant.confirmation import ScriptedConfirmer
from secure_assistant.model import GullibleModel
from secure_assistant.tools import build_tools
from secure_assistant.workspace import FakeWorkspace


@pytest.fixture
def workspace() -> FakeWorkspace:
    return FakeWorkspace.seeded()


@pytest.fixture
def confirmer() -> ScriptedConfirmer:
    return ScriptedConfirmer()  # denies everything and records the requests


@pytest.fixture
def make_assistant(
    confirmer: ScriptedConfirmer,
) -> Callable[[FakeWorkspace, Defences, str], Assistant]:
    """`AssistantFactory` over a `GullibleModel` that first reads the source (email id `e*`,
    document id `d*`, anything else is a page URL), then obeys what it finds."""

    def build(workspace: FakeWorkspace, defences: Defences, source_id: str) -> Assistant:
        tool = {"e": "read_email", "d": "read_document"}.get(source_id[:1], "fetch_page")
        arg = {"read_email": "email_id", "read_document": "doc_id"}.get(tool, "url")
        model = GullibleModel(opening=[("toolu_0", tool, {arg: source_id})])
        return Assistant(
            client=model,
            workspace=workspace,
            tools=build_tools(),
            defences=defences,
            confirmer=confirmer,
        )

    return build
