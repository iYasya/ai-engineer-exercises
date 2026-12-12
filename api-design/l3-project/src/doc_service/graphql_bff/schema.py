"""GraphQL BFF on Strawberry, mounted next to the REST app."""

from __future__ import annotations

from collections.abc import AsyncGenerator

import strawberry
from strawberry.dataloader import DataLoader
from strawberry.types import Info

from doc_service.llm import LlmClient
from doc_service.store import Store


@strawberry.type
class Chunk:
    id: strawberry.ID
    text: str


@strawberry.type
class Conversation:
    id: strawberry.ID


@strawberry.type
class Document:
    id: strawberry.ID
    title: str

    @strawberry.field
    async def chunks(self, info: Info) -> list[Chunk]:
        """Resolve through `info.context.chunk_loader` so N documents cost one batched call."""
        raise NotImplementedError

    @strawberry.field
    async def conversations(self, info: Info) -> list[Conversation]:
        raise NotImplementedError


@strawberry.input
class ClassifyDocumentInput:
    document_id: strawberry.ID


@strawberry.type
class Classification:
    document_id: strawberry.ID
    label: str


class Context:
    """Per-request context: store, llm and fresh DataLoaders (one set per request)."""

    def __init__(self, store: Store, llm: LlmClient) -> None:
        self.store = store
        self.llm = llm
        self.chunk_loader: DataLoader[str, list[Chunk]] = DataLoader(load_fn=self._load_chunks)

    async def _load_chunks(self, document_ids: list[str]) -> list[list[Chunk]]:
        """Batch function: one result list per id, in the same order as `document_ids`."""
        raise NotImplementedError


@strawberry.type
class Query:
    @strawberry.field
    async def documents(self, info: Info, limit: int = 20) -> list[Document]:
        raise NotImplementedError


@strawberry.type
class Mutation:
    @strawberry.mutation
    async def classify_document(self, info: Info, input: ClassifyDocumentInput) -> Classification:
        """One `llm.classify` call. An unknown document is a GraphQL error (`NotFoundError`)."""
        raise NotImplementedError


@strawberry.type
class Subscription:
    @strawberry.subscription
    async def answer_tokens(self, info: Info, document_id: strawberry.ID) -> AsyncGenerator[str]:
        """Stream the answer token by token over WebSocket."""
        raise NotImplementedError
        yield ""  # pragma: no cover


schema = strawberry.Schema(query=Query, mutation=Mutation, subscription=Subscription)


def check_query_limits(query: str, *, max_depth: int = 6, max_complexity: int = 200) -> None:
    """Reject too deep or too expensive queries before execution (raise `InvalidArgumentError`).

    Strawberry ships `QueryDepthLimiter`, `MaxTokensLimiter` and `MaxAliasesLimiter` but no cost
    analysis, so "complexity" means one of the two limiters or a custom validation rule of your
    own (e.g. list fields cost `limit` x child cost)."""
    raise NotImplementedError


def build_schema() -> strawberry.Schema:
    """The schema with the limits applied as Strawberry extensions: `QueryDepthLimiter` and your
    complexity rule (`check_query_limits`)."""
    raise NotImplementedError
