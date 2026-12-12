"""Citations: parse `[chunk_id]` markers and verify each against the chunks sent to the model."""

from __future__ import annotations

from collections.abc import Collection, Sequence
from dataclasses import dataclass

from rag_service.models import Citation, ScoredChunk


@dataclass(frozen=True, slots=True)
class CitationCheck:
    cited: tuple[str, ...]  # ids in order of first appearance, deduplicated
    invented: tuple[str, ...]  # cited but not in the prompt

    @property
    def ok(self) -> bool:
        raise NotImplementedError


def check_citations(answer: str, allowed_ids: Collection[str]) -> CitationCheck:
    """Find every `[id]` marker; ids not in `allowed_ids` are `invented`. Be careful with
    `[1]`-style brackets in prose and code, and with ids that are prefixes of other ids."""
    raise NotImplementedError


def to_citations(cited: Sequence[str], chunks: Sequence[ScoredChunk]) -> tuple[Citation, ...]:
    """Map verified ids to `Citation`s (link, section, page). Unknown id -> `KeyError`."""
    raise NotImplementedError


def render_cited_passages(answer: str, citations: Sequence[Citation]) -> str:
    """CLI/UI text: the answer, then each cited passage with its source link. Also the place
    to show Citations API quotes if you enable `"citations": {"enabled": true}`."""
    raise NotImplementedError
