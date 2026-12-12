"""PR eval gate: a bundle change may merge only if its eval scores clear the thresholds."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path
from typing import Protocol

from llm_release.models import Frozen, ModelParams, ReleaseBundle
from llm_release.serving import LLMClient


class BundleSpec(Frozen):
    """A bundle definition file in the repo (`bundles/<name>.yaml`), the thing a PR changes:
    the prompt text, the model params and the tool schema version. Publishing it creates a
    prompt version and a bundle in the registry (identical content is a no-op)."""

    prompt_name: str
    prompt_text: str
    params: ModelParams
    tool_schema_version: str


def load_bundle_spec(path: Path) -> BundleSpec:
    """Parse one bundle YAML file (`yaml.safe_load`, then pydantic validation). Raises ValueError
    on invalid YAML or a missing/extra field; `params.model` must be a pinned id, not an alias."""
    raise NotImplementedError


class EvalCase(Frozen):
    case_id: str
    ticket_text: str
    must_include: list[str]


class EvalRunner(Protocol):
    """Runs a bundle over the golden set offline; returns per-case pass/fail."""

    async def run(self, bundle: ReleaseBundle, cases: Sequence[EvalCase]) -> dict[str, bool]: ...


class LlmEvalRunner:
    """The real `EvalRunner`: calls `client` for every case (bounded concurrency) and passes a case
    when the reply contains every `must_include` string (case-insensitive). A provider error fails
    that case. Live-tested only; offline tests use a scripted client."""

    def __init__(self, client: LLMClient, max_concurrency: int = 4) -> None:
        raise NotImplementedError

    async def run(self, bundle: ReleaseBundle, cases: Sequence[EvalCase]) -> dict[str, bool]:
        raise NotImplementedError


def load_cases(path: Path) -> list[EvalCase]:
    """Read the golden set (one `EvalCase` JSON object per line; labelled Bitext customer-support
    tickets). Raises ValueError on a bad line, a duplicate `case_id`, or fewer than 50 cases (the
    gate needs at least 50 labelled tickets)."""
    raise NotImplementedError


class GateThresholds(Frozen):
    min_pass_rate: float = 0.9
    max_regressions: int = 0
    """Cases that passed on the baseline bundle and fail on the candidate."""


class GateResult(Frozen):
    passed: bool
    pass_rate: float
    regressions: list[str]
    reasons: list[str]


async def evaluate_gate(
    candidate: ReleaseBundle,
    baseline: ReleaseBundle,
    runner: EvalRunner,
    cases: Sequence[EvalCase],
    thresholds: GateThresholds,
) -> GateResult:
    """Run both bundles on `cases`; fail on a low pass rate or too many regressions.
    `reasons` lists every violated rule in plain text. Empty `cases` is an error (ValueError)."""
    raise NotImplementedError


def changed_bundle_files(changed_paths: Sequence[str]) -> list[str]:
    """Filter a PR's changed paths down to bundle definitions (`bundles/*.yaml`); the CI job runs
    the gate only when this is non-empty."""
    raise NotImplementedError
