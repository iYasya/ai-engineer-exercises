"""Mapping change: new index, reindex, atomic alias switch, and a load test around it."""

from __future__ import annotations

import threading
from collections.abc import Callable, Sized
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
    empty: int
    errors: list[str]


class LoadTest:
    """Calls `search()` every `interval` seconds from `workers` threads until `stop()`.

    A call that raises counts as `failed`; a call that returns an empty result counts as `empty`.
    The project asks for one poll every 50 ms, so the default is `workers=1, interval=0.05`.
    """

    def __init__(
        self, search: Callable[[], Sized], *, workers: int = 1, interval: float = 0.05
    ) -> None:
        self.search = search
        self.workers = workers
        self.interval = interval
        self._stop = threading.Event()

    def start(self) -> None:
        raise NotImplementedError

    def stop(self) -> LoadResult:
        """Stop the workers, join them and return the totals."""
        raise NotImplementedError
