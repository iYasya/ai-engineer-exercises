"""FastAPI application with the top-k endpoint."""

from __future__ import annotations

from fastapi import FastAPI

from vector_search.store import VectorStore


def create_app(store: VectorStore) -> FastAPI:
    """Build the app around an injected store (a fake in unit tests, `PgVectorStore` in prod).

    `POST /search` takes a `SearchRequest` and returns a `SearchResponse`:
    - 200 with exactly `k` hits when the tenant/type slice holds at least `k` chunks, fewer
      only when it holds fewer; an unknown tenant is 200 with an empty list, not 404;
    - 422 for a wrong vector dimension, an empty `doc_types` list or `k` out of range;
    - the tenant filter is mandatory and never taken from anything but the request body.
    """
    raise NotImplementedError
