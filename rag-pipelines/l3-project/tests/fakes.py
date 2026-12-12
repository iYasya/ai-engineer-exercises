"""Working test infrastructure: deterministic fakes for every port. No network, no database.

- `HashEmbedder`: bag-of-words hashed into `dimension` buckets, L2-normalised, so texts that
  share words are close. Counts calls so tests can assert "no re-embedding".
- `InMemoryVectorStore`: brute-force cosine search that applies the ACL rule from
  `Principal`. Records every `search` call in `.searches` for spy-style assertions.
- `KeywordReranker`: score = share of query words found in the chunk.
- `ScriptedGenerator`: returns the given texts in order and records the context it was given.
"""

from __future__ import annotations

import hashlib
import math
import re
from collections.abc import Sequence

from rag_service.models import Chunk, Principal, ScoredChunk, SourceDocument, Usage
from rag_service.protocols import Generation

WORD = re.compile(r"[a-z0-9]+")


def words(text: str) -> list[str]:
    return WORD.findall(text.lower())


def rough_tokens(text: str) -> int:
    """Token counter for tests: one token per word."""
    return len(words(text))


class HashEmbedder:
    def __init__(self, dimension: int = 64) -> None:
        self._dimension = dimension
        self.calls = 0
        self.texts_embedded = 0

    @property
    def dimension(self) -> int:
        return self._dimension

    async def embed(self, texts: Sequence[str]) -> list[list[float]]:
        self.calls += 1
        self.texts_embedded += len(texts)
        return [self._vector(t) for t in texts]

    def _vector(self, text: str) -> list[float]:
        vec = [0.0] * self._dimension
        for w in words(text):
            bucket = int(hashlib.md5(w.encode()).hexdigest(), 16) % self._dimension
            vec[bucket] += 1.0
        norm = math.sqrt(sum(x * x for x in vec)) or 1.0
        return [x / norm for x in vec]


class InMemoryVectorStore:
    def __init__(self) -> None:
        self.docs: dict[str, SourceDocument] = {}
        self.chunks: dict[str, list[tuple[Chunk, list[float]]]] = {}
        self.searches: list[tuple[int, Principal]] = []

    async def upsert_document(
        self,
        doc: SourceDocument,
        chunks: Sequence[Chunk],
        embeddings: Sequence[Sequence[float]],
    ) -> None:
        self.docs[doc.doc_id] = doc
        self.chunks[doc.doc_id] = [(c, list(e)) for c, e in zip(chunks, embeddings, strict=True)]

    async def delete_document(self, doc_id: str) -> int:
        self.docs.pop(doc_id, None)
        return len(self.chunks.pop(doc_id, []))

    async def get_content_hash(self, doc_id: str) -> str | None:
        doc = self.docs.get(doc_id)
        return doc.content_hash if doc else None

    async def search(
        self, embedding: Sequence[float], *, k: int, principal: Principal
    ) -> list[ScoredChunk]:
        self.searches.append((k, principal))
        scored = [
            ScoredChunk(chunk, sum(a * b for a, b in zip(embedding, vec, strict=True)))
            for doc_id, items in self.chunks.items()
            if self._readable(self.docs[doc_id], principal)
            for chunk, vec in items
        ]
        return sorted(scored, key=lambda s: s.score, reverse=True)[:k]

    async def count_chunks(self) -> int:
        return sum(len(v) for v in self.chunks.values())

    @staticmethod
    def _readable(doc: SourceDocument, principal: Principal) -> bool:
        return not doc.acl_groups or bool(doc.acl_groups & principal.groups)


class KeywordReranker:
    async def rerank(self, query: str, candidates: Sequence[ScoredChunk]) -> list[ScoredChunk]:
        q = set(words(query))
        rescored = [
            ScoredChunk(c.chunk, len(q & set(words(c.chunk.text))) / (len(q) or 1))
            for c in candidates
        ]
        return sorted(rescored, key=lambda s: s.score, reverse=True)


class ScriptedGenerator:
    def __init__(self, *texts: str) -> None:
        self._texts = list(texts)
        self.contexts: list[Sequence[ScoredChunk]] = []

    async def generate(self, question: str, context: Sequence[ScoredChunk]) -> Generation:
        self.contexts.append(context)
        return Generation(text=self._texts.pop(0), usage=Usage(input_tokens=100, output_tokens=20))
