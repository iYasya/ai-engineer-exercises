"""Fixtures are real: a tiny labelled set and scripted categorisers. Tests never call a model."""

from __future__ import annotations

import pytest

from discovery_dossier.dataset import seed_examples
from discovery_dossier.models import LabelledExample
from discovery_dossier.systems import ScriptedCategoriser


@pytest.fixture
def examples() -> list[LabelledExample]:
    return seed_examples()


@pytest.fixture
def perfect_model(examples: list[LabelledExample]) -> ScriptedCategoriser:
    return ScriptedCategoriser("perfect", {e.id: e.expected for e in examples})


@pytest.fixture
def flawed_model(examples: list[LabelledExample]) -> ScriptedCategoriser:
    """Wrong on id 2, abstains on id 5, otherwise right."""
    answers: dict[str, str | None] = {e.id: e.expected for e in examples}
    answers["2"] = "transport"
    answers["5"] = None
    return ScriptedCategoriser("flawed", answers)
