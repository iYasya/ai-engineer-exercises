"""Regression gate: locks the final config in with thresholds."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from pydantic import BaseModel, Field

from inference_report.client import StreamingClient
from inference_report.models import ConfigReport, LengthDistribution, ServerConfig, Slo


class Thresholds(BaseModel):
    """Limits the final config must stay within. Derive them from your measured run."""

    max_ttft_p95_s: float = Field(gt=0)
    max_itl_p95_s: float = Field(gt=0)
    min_goodput_req_s: float = Field(gt=0)
    max_cost_per_1m_output_tokens: float = Field(gt=0)


class RegressionSpec(BaseModel):
    """Everything the gate needs to re-run the final config's benchmark (one JSON file)."""

    config: ServerConfig
    dist: LengthDistribution
    slo: Slo
    request_rate: float = Field(gt=0)
    num_requests: int = Field(gt=0)
    seed: int
    thresholds: Thresholds
    base_url: str
    """Where the final config is already being served, e.g. `http://localhost:8000`."""
    model: str


def load_spec(path: Path) -> RegressionSpec:
    """Read a `RegressionSpec` JSON file. `ValueError` with a readable message for a missing file,
    invalid JSON or a schema mismatch."""
    raise NotImplementedError


def check_regression(report: ConfigReport, thresholds: Thresholds) -> list[str]:
    """Human-readable violations (empty when everything is within limits).

    A limit that is exactly met passes. Each violation names the metric, the measured value and
    the limit.
    """
    raise NotImplementedError


async def run_regression(spec: RegressionSpec, client: StreamingClient) -> list[str]:
    """Run the benchmark of `spec` through `client` (`run_benchmark` + `summarize`) and return
    `check_regression` of the resulting report. Tests pass a `FakeEngine`."""
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point `inference-regression SPEC_JSON`: load the spec, build a
    `VllmStreamClient` for `spec.base_url` / `spec.model`, call `run_regression`, print the
    violations and return 1 if there are any, 0 otherwise, 2 for a bad spec file."""
    raise NotImplementedError
