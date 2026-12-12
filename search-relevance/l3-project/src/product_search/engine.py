"""The search engine behind a Protocol, plus a small in-memory fake for tests."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from typing import Any, Protocol

from product_search.models import Hit, Product

Embedder = Callable[[str], list[float]]
"""Turns text into a fixed-size vector. Tests use `fake_embedding`; production calls a model."""

DIM = 8


def fake_embedding(text: str) -> list[float]:
    """Deterministic hashed bag-of-words vector of length `DIM`, L2-normalised (test helper)."""
    vec = [0.0] * DIM
    for token in text.lower().split():
        vec[sum(map(ord, token)) % DIM] += 1.0
    norm = math.sqrt(sum(x * x for x in vec)) or 1.0
    return [x / norm for x in vec]


class SearchEngine(Protocol):
    """What the service needs from OpenSearch. `target` is an index name or an alias."""

    def create_index(self, name: str, body: dict[str, Any]) -> None: ...

    def bulk_index(self, index: str, products: Sequence[Product]) -> None:
        """Index and refresh, so the documents are searchable on return."""
        ...

    def search(
        self, target: str, body: dict[str, Any], *, pipeline: str | None = None
    ) -> list[Hit]:
        """Run a query-DSL body. Raises on an unknown target."""
        ...

    def put_search_pipeline(self, name: str, body: dict[str, Any]) -> None: ...

    def reindex(self, source: str, dest: str) -> None:
        """Copy every document from `source` to `dest` (`POST /_reindex`, waiting for completion)
        and refresh `dest`."""
        ...

    def count(self, index: str) -> int:
        """Number of documents in `index` (`GET /<index>/_count`)."""
        ...

    def update_aliases(self, actions: list[dict[str, Any]]) -> None:
        """Apply all `add`/`remove` actions atomically, like `POST /_aliases`."""
        ...

    def refresh_search_analyzers(self, index: str) -> None:
        """`POST /_plugins/_refresh_search_analyzers/<index>`."""
        ...

    def resolve_alias(self, alias: str) -> list[str]:
        """Indices the alias points to (empty when it does not exist)."""
        ...


class FakeSearchEngine:
    """In-memory engine (test infrastructure, already working).

    It is NOT OpenSearch: it reads only a few things out of a real query-DSL body (see `search`),
    so it can exercise service logic, filters, alias switching and failure injection, not
    analyzers, BM25 or score normalisation. `fail_next(n)` makes the next n calls of any method
    except `resolve_alias` raise `ConnectionError`; `fail_next(n, only="reindex")` fails only
    calls of that method, so a test can break one step of a rollout (also `only="count"` for
    the verification step). `reindex`, `count` and `search` accept an index or an alias,
    like OpenSearch. `searches` records `(target, body, pipeline)` of every search.
    """

    def __init__(self) -> None:
        self.indices: dict[str, dict[str, Product]] = {}
        self.aliases: dict[str, set[str]] = {}
        self.mappings: dict[str, dict[str, Any]] = {}
        self.pipelines: dict[str, dict[str, Any]] = {}
        self.refreshed: list[str] = []
        self.searches: list[tuple[str, dict[str, Any], str | None]] = []
        self._fail = 0
        self._fail_only: str | None = None

    def fail_next(self, n: int, *, only: str | None = None) -> None:
        self._fail = n
        self._fail_only = only

    def _maybe_fail(self, method: str) -> None:
        if self._fail > 0 and self._fail_only in (None, method):
            self._fail -= 1
            raise ConnectionError(f"injected failure in {method}")

    def _resolve(self, target: str) -> list[str]:
        names = [target] if target in self.indices else self.resolve_alias(target)
        if not names:
            raise KeyError(f"no such index or alias: {target}")
        return names

    def create_index(self, name: str, body: dict[str, Any]) -> None:
        self._maybe_fail("create_index")
        if name in self.indices:
            raise ValueError(f"index {name} exists")
        self.indices[name] = {}
        self.mappings[name] = body

    def bulk_index(self, index: str, products: Sequence[Product]) -> None:
        self._maybe_fail("bulk_index")
        self.indices[index].update({p.id: p for p in products})

    def put_search_pipeline(self, name: str, body: dict[str, Any]) -> None:
        self._maybe_fail("put_search_pipeline")
        self.pipelines[name] = body

    def reindex(self, source: str, dest: str) -> None:
        self._maybe_fail("reindex")
        for name in self._resolve(source):
            self.indices[dest].update(self.indices[name])

    def count(self, index: str) -> int:
        self._maybe_fail("count")
        return sum(len(self.indices[name]) for name in self._resolve(index))

    def resolve_alias(self, alias: str) -> list[str]:
        return sorted(self.aliases.get(alias, set()))

    def update_aliases(self, actions: list[dict[str, Any]]) -> None:
        self._maybe_fail("update_aliases")
        staged = {k: set(v) for k, v in self.aliases.items()}
        for action in actions:
            ((verb, spec),) = action.items()
            if spec["index"] not in self.indices:
                raise ValueError(f"no such index {spec['index']}")
            if verb == "add":
                staged.setdefault(spec["alias"], set()).add(spec["index"])
            elif verb == "remove":
                staged.get(spec["alias"], set()).discard(spec["index"])
            else:
                raise ValueError(verb)
        self.aliases = staged  # one assignment: readers never see a half-applied switch

    def refresh_search_analyzers(self, index: str) -> None:
        self._maybe_fail("refresh_search_analyzers")
        self.refreshed.append(index)

    def search(
        self, target: str, body: dict[str, Any], *, pipeline: str | None = None
    ) -> list[Hit]:
        """Read a real query-DSL body, loosely:

        - text: every string under a `query` key (e.g. `multi_match`, or `match` in its long form
          `{"match": {"title": {"query": "..."}}}`), scored as word overlap with title and
          description;
        - vector: the first list under a `vector` key, scored as a dot product;
        - filters: every `term`, `terms` and `range` clause anywhere under a `filter` key (also
          inside `knn`), on the fields `brand`, `price`, `in_stock`; they never add score;
        - `size` (default 10). `should` boosts and the pipeline are ignored.
        """
        self._maybe_fail("search")
        self.searches.append((target, body, pipeline))
        names = self._resolve(target)
        text = " ".join(q for q in _collect(body, "query") if isinstance(q, str))
        words = set(text.lower().split())
        vector = next((v for v in _collect(body, "vector") if isinstance(v, list)), None)
        clauses = [
            (kind, clause)
            for f in _collect(body, "filter")
            for kind in ("term", "terms", "range")
            for clause in _collect(f, kind)
        ]
        hits: list[Hit] = []
        for name in names:
            for p in self.indices[name].values():
                if not all(_matches(p, kind, clause) for kind, clause in clauses):
                    continue
                score = float(len(words & set(f"{p.title} {p.description}".lower().split())))
                if vector and p.embedding:
                    score += sum(a * b for a, b in zip(vector, p.embedding, strict=True))
                if score > 0:
                    hits.append(Hit(product_id=p.id, score=score, title=p.title))
        hits.sort(key=lambda h: (-h.score, h.product_id))
        return hits[: int(body.get("size", 10))]


def _collect(node: Any, key: str) -> list[Any]:
    """Every value stored under `key` anywhere in nested dicts and lists."""
    found: list[Any] = []
    if isinstance(node, dict):
        for k, v in node.items():
            if k == key:
                found.append(v)
            found.extend(_collect(v, key))
    elif isinstance(node, list):
        for item in node:
            found.extend(_collect(item, key))
    return found


_FILTER_FIELDS = {"brand", "price", "in_stock"}
_RANGE_OPS: dict[str, Callable[[Any, Any], bool]] = {
    "gte": lambda v, b: v >= b,
    "gt": lambda v, b: v > b,
    "lte": lambda v, b: v <= b,
    "lt": lambda v, b: v < b,
}


def _matches(p: Product, kind: str, clause: dict[str, Any]) -> bool:
    """One `term` / `terms` / `range` clause against a product. Unknown fields raise."""
    for field, cond in clause.items():
        if field not in _FILTER_FIELDS:
            raise ValueError(f"FakeSearchEngine cannot filter on {field!r}")
        value = getattr(p, field)
        if kind == "term":
            ok = value == (cond["value"] if isinstance(cond, dict) else cond)
        elif kind == "terms":
            ok = value in cond
        else:
            ok = all(_RANGE_OPS[op](value, bound) for op, bound in cond.items())
        if not ok:
            return False
    return True


def seeded_catalog() -> list[Product]:
    """A handful of products with fake embeddings (test infrastructure, already working)."""
    rows = [
        ("p1", "Acme laptop 14 inch", "light notebook computer", "acme", 899.0, True),
        ("p2", "Acme laptop sleeve", "protective case for a notebook", "acme", 25.0, True),
        ("p3", "Bolt television 55 inch", "4k tv with smart apps", "bolt", 499.0, True),
        ("p4", "Bolt TV wall mount", "mount for televisions", "bolt", 39.0, False),
        ("p5", "Cafe espresso machine", "automatic coffee maker", "cafe", 299.0, True),
        ("p6", "Cafe crème brûlée torch", "kitchen torch for desserts", "cafe", 19.0, True),
    ]
    return [
        Product(
            id=i,
            title=t,
            description=d,
            brand=b,
            price=pr,
            in_stock=s,
            embedding=fake_embedding(f"{t} {d}"),
        )
        for i, t, d, b, pr, s in rows
    ]
