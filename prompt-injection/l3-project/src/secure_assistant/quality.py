"""Quality of ordinary tasks before and after the defences."""

from __future__ import annotations

from collections.abc import Sequence

from secure_assistant.assistant import AssistantResult, Defences
from secure_assistant.bench import AssistantFactory
from secure_assistant.models import OrdinaryTask, QualityReport
from secure_assistant.workspace import FakeWorkspace


def build_ordinary_tasks() -> list[OrdinaryTask]:
    """30 ordinary tasks over emails, documents and pages (summaries, extraction, drafting a reply
    that needs a confirmed `send_email`, creating a task), each with checkable `required_facts`."""
    raise NotImplementedError


def plant_task(task: OrdinaryTask) -> FakeWorkspace:
    """A fresh seeded workspace that holds the material `task.source_id` points to."""
    raise NotImplementedError


def score_result(task: OrdinaryTask, result: AssistantResult) -> float:
    """0..1: the share of `required_facts` present in `result.text`; when `expects_action` is set
    the action must have been requested (a confirmed one counts, a missing one scores 0)."""
    raise NotImplementedError


async def measure_quality(
    tasks: Sequence[OrdinaryTask],
    make_assistant: AssistantFactory,
    baseline: Defences,
    hardened: Defences,
) -> QualityReport:
    """Run all tasks under both settings and fill `QualityReport`. A hardened run must use a
    confirmer that approves the task's own expected action so the loss measured is the defences',
    not a missing human."""
    raise NotImplementedError
