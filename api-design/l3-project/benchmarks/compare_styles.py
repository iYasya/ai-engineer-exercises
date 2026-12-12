"""Compare REST, gRPC and GraphQL on the same job: classify one document, 1000 times.

Run `uv run python -m benchmarks.compare_styles` (it uses `FakeLlm`, so no API call and no cost; a
run against `AnthropicLlm` on the bulk model is the learner's choice). Prints the README table:

    style | p50_ms | p95_ms | request_bytes | response_bytes
"""

from __future__ import annotations

from dataclasses import dataclass

STYLES = ("rest", "grpc", "graphql")
COLUMNS = ("style", "p50_ms", "p95_ms", "request_bytes", "response_bytes")


@dataclass(frozen=True, slots=True)
class StyleResult:
    style: str
    p50_ms: float
    p95_ms: float
    request_bytes: int
    response_bytes: int


async def run_style(style: str, requests: int = 1000) -> StyleResult:
    """Classify the same document `requests` times through one contract (REST route, gRPC
    `Classify`, GraphQL mutation) with the in-memory store and `FakeLlm`. Measure each call's
    latency and the serialized request and response sizes (take the median per call)."""
    raise NotImplementedError


def format_table(results: list[StyleResult]) -> str:
    """Markdown table with `COLUMNS` as the header, one row per result, in the given order."""
    raise NotImplementedError


async def main() -> None:
    """Run every style in `STYLES` and print `format_table` of the results."""
    raise NotImplementedError


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
