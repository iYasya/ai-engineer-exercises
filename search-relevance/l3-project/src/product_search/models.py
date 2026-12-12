"""Shared data models."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field


class Product(BaseModel):
    id: str
    title: str
    description: str
    brand: str
    price: float
    in_stock: bool = True
    embedding: list[float] | None = None


class SearchMode(StrEnum):
    BM25 = "bm25"
    KNN = "knn"
    HYBRID = "hybrid"


class Filters(BaseModel):
    """Attribute filters. They narrow the result set but must never change scores."""

    min_price: float | None = None
    max_price: float | None = None
    in_stock: bool | None = None
    brands: list[str] = Field(default_factory=list)


class SearchRequest(BaseModel):
    query: str
    mode: SearchMode = SearchMode.HYBRID
    filters: Filters = Field(default_factory=Filters)
    boost_brand: str | None = None
    size: int = Field(default=10, ge=1, le=100)


class Hit(BaseModel):
    product_id: str
    score: float
    title: str = ""
