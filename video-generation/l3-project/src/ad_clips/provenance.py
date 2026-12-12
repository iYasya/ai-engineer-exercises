"""Marking outputs as AI-generated: a C2PA manifest or, as a fallback, container metadata."""

from __future__ import annotations

from dataclasses import dataclass

from ad_clips.models import ClipMetadata


@dataclass(frozen=True)
class ProvenanceInfo:
    ai_generated: bool
    generator: str | None  # model id
    method: str  # "c2pa" or "metadata"


def embed_provenance(video: bytes, metadata: ClipMetadata) -> bytes:
    """Return the video with an AI-generation marker (model id, "AI-generated" assertion).

    Use `c2pa-python` (the `provenance` extra, imported lazily) for a real manifest, or write
    MP4 metadata tags and document the weaker guarantee. The video frames must not change.
    """
    raise NotImplementedError


def read_provenance(video: bytes) -> ProvenanceInfo | None:
    """Return the marker written by `embed_provenance`, or None if the video has none."""
    raise NotImplementedError
