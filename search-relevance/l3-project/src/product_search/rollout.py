"""Mapping change: new index, reindex, atomic alias switch, and a load test around it."""

from __future__ import annotations

import threading
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from product_search.engine import SearchEngine


def switch_alias(engine: SearchEngine, alias: str, new_index: str) -> str:
    """Point `alias` at `new_index` with ONE `update_aliases` call (remove old + add new).

    Returns the old index name. Raises `LookupError` when the alias points to no index.
    """
    raise NotImplementedError


def rollout(engine: SearchEngine, alias: str, new_version: str, new_body: dict[str, Any]) -> str:
    """Create `<alias>-<new_version>` with `new_body`, copy the current index into it with
    `engine.reindex`, verify with `engine.count` that the document counts match, then
    `switch_alias`. Returns the new index name.

    If copying or verification fails, the alias is left untouched and the half-built index is
    not switched in.
    """
    raise NotImplementedError


@dataclass
class LoadResult:
    total: int
    failed: int
    errors: list[str]


class LoadTest:
    """Fires `search()` from `workers` threads until `stop()`; counts failures."""

    def __init__(self, search: Callable[[], object], *, workers: int = 8) -> None:
        self.search = search
        self.workers = workers
        self._stop = threading.Event()

    def start(self) -> None:
        raise NotImplementedError

    def stop(self) -> LoadResult:
        """Stop the workers, join them and return the totals."""
        raise NotImplementedError
