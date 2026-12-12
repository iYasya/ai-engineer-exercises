"""Per-request trace: stage latency, tokens and cost, logged as one structured record."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import AbstractContextManager
from dataclasses import dataclass, field

from rag_service.models import Usage


@dataclass(slots=True)
class Trace:
    request_id: str
    stages_ms: dict[str, float] = field(default_factory=dict)  # embed, search, rerank, ...
    usage: Usage = field(default_factory=Usage)
    cost_usd: float = 0.0
    chunk_ids_in_prompt: list[str] = field(default_factory=list)
    outcome: str = ""

    def stage(self, name: str) -> AbstractContextManager[None]:
        """Context manager recording the wall time of a stage (also when it raises). Re-entering
        a stage name adds to it (regeneration)."""
        raise NotImplementedError

    def add_usage(
        self, usage: Usage, *, price_in_per_mtok: float, price_out_per_mtok: float
    ) -> None:
        """Accumulate tokens and cost over several LLM calls."""
        raise NotImplementedError

    def to_log_record(self) -> dict[str, object]:
        """JSON-serialisable record: request id, stages, tokens, cost, chunk ids, outcome. No
        question text if you treat it as sensitive: decide and document."""
        raise NotImplementedError


def iter_stage_names(trace: Trace) -> Iterator[str]:
    return iter(trace.stages_ms)
