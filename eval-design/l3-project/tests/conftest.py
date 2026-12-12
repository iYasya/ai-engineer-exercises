"""Test infrastructure: a scripted `FakeClassifier` (no model, no network) and small in-memory
golden sets and runs. Everything here already works; the tests you write build on it."""

from __future__ import annotations

import json
from collections.abc import Mapping
from pathlib import Path

import pytest

from ticket_evals.models import (
    GoldenCase,
    GoldenSet,
    Label,
    Prediction,
    Run,
    Tags,
    TicketInput,
)


class FakeClassifier:
    """Answers from a `{ticket text: raw text}` script; unknown tickets get `default`."""

    def __init__(self, name: str, script: Mapping[str, str], default: str = "") -> None:
        self.name = name
        self.script = dict(script)
        self.default = default
        self.calls: list[TicketInput] = []

    def classify(self, ticket: TicketInput) -> str:
        self.calls.append(ticket)
        return self.script.get(ticket.text, self.default)


def label_json(category: str, intent: str = "payment_issue") -> str:
    return json.dumps({"category": category, "intent": intent})


def make_case(
    case_id: str,
    category: str = "PAYMENT",
    intent: str = "payment_issue",
    *,
    segment: str = "payments",
    difficulty: str = "easy",
    source: str = "synthetic",
) -> GoldenCase:
    return GoldenCase.model_validate(
        {
            "id": case_id,
            "input": {"text": f"ticket text {case_id}"},
            "reference": {"category": category, "intent": intent},
            "tags": {"segment": segment, "difficulty": difficulty, "source": source},
        }
    )


def make_prediction(case: GoldenCase, label: Label | None, raw: str | None = None) -> Prediction:
    text = raw if raw is not None else (label.model_dump_json() if label else "not json")
    return Prediction(case_id=case.id, raw=text, label=label)


def make_run(name: str, golden: GoldenSet, correct: set[str]) -> Run:
    """A run that is right (copies the reference) on `correct` ids and wrong on the others.
    A wrong label differs from the reference in BOTH fields, so every label metric fails."""
    predictions = []
    for case in golden.cases:
        if case.id in correct:
            predictions.append(make_prediction(case, case.reference))
        else:
            wrong = Label(
                category="CONTACT" if case.reference.category != "CONTACT" else "ACCOUNT",
                intent=(
                    "contact_customer_service"
                    if case.reference.intent != "contact_customer_service"
                    else "create_account"
                ),
            )
            predictions.append(make_prediction(case, wrong))
    return Run(name=name, dataset_version=golden.version, predictions=predictions)


@pytest.fixture
def small_golden() -> GoldenSet:
    """Ten cases over two segments and two difficulties, three of them edge cases."""
    cases = [
        make_case(
            f"c{i:02d}",
            "PAYMENT" if i % 2 else "ACCOUNT",
            "payment_issue" if i % 2 else "recover_password",
            segment="payments" if i % 2 else "accounts",
            difficulty="hard" if i < 4 else "easy",
            source="edge" if i < 3 else "bitext",
        )
        for i in range(10)
    ]
    return GoldenSet(version="v1", cases=cases)


@pytest.fixture
def golden_file(tmp_path: Path, small_golden: GoldenSet) -> Path:
    path = tmp_path / "golden_v1.jsonl"
    path.write_text("\n".join(c.model_dump_json() for c in small_golden.cases) + "\n")
    return path


@pytest.fixture
def tags_of_first_case(small_golden: GoldenSet) -> Tags:
    return small_golden.cases[0].tags
