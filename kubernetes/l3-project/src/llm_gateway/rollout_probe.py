"""Measurement tool for criteria 2 and 3: opens long SSE streams and in-flight load against the
gateway and reports broken streams and errors. Runs from a laptop through `kubectl port-forward`
(or from a Job in the cluster) while `kubectl rollout restart` or the HPA load test runs."""

from __future__ import annotations

from dataclasses import dataclass

from llm_gateway.models import StreamResult


@dataclass(frozen=True)
class RolloutReport:
    total: int
    completed: int
    broken: int
    """Streams that started and did not end with `done` (cut mid-stream)."""
    refused: int
    """Streams that never started (connection refused, 5xx before the first event)."""
    longest_seconds: float


async def run_streams(
    base_url: str,
    concurrency: int,
    duration_seconds: float,
    prompt: str,
) -> list[StreamResult]:
    """Keep `concurrency` streams open against `POST {base_url}/v1/chat/stream`, replacing each
    one as it finishes, for `duration_seconds`. Never raises on a failed stream: records it in the
    result so the caller can count it."""
    raise NotImplementedError


def summarize(results: list[StreamResult]) -> RolloutReport:
    """Aggregate results. A stream with events but no terminal `done` is `broken`; a stream that
    never received an event is `refused`. An empty list gives an all-zero report."""
    raise NotImplementedError


def main() -> None:
    """CLI: `python -m llm_gateway.rollout_probe --url ... --concurrency N --duration S`.
    Print the report and exit non-zero if any stream is broken."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
