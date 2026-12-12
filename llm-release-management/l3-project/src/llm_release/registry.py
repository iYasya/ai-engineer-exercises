"""Versioned bundle registry with labels. Backed by Langfuse or a PostgreSQL table in real use."""

from __future__ import annotations

from collections.abc import Callable
from datetime import datetime
from typing import Protocol

from psycopg import Connection
from psycopg.rows import TupleRow

from llm_release.models import ModelParams, PromptVersion, ReleaseBundle
from llm_release.releaselog import ReleaseLog


def compute_bundle_id(prompt: PromptVersion, params: ModelParams, tool_schema_version: str) -> str:
    """Deterministic content hash (e.g. `b_` + first 12 hex of sha256 over canonical JSON).
    Same content gives the same id in any process; changing any single field changes it."""
    raise NotImplementedError


class Clock(Protocol):
    def __call__(self) -> float:
        """Seconds, monotonic."""
        ...


class RegistryUnavailable(Exception):
    """The registry backend cannot be reached."""


class Registry(Protocol):
    """Source of truth for bundles. Versions are immutable; labels are movable pointers."""

    def publish_prompt(self, name: str, text: str) -> PromptVersion:
        """Store a new prompt version (previous version + 1). Never edits an existing one."""
        ...

    def publish_bundle(
        self, prompt: PromptVersion, params: ModelParams, tool_schema_version: str
    ) -> ReleaseBundle:
        """Create the bundle. Publishing identical content again returns the existing bundle."""
        ...

    def set_label(self, label: str, bundle_id: str, actor: str) -> None:
        """Point `label` (`production`, `staging`, ...) at a bundle and log it.
        Raises KeyError for an unknown bundle. Moving a label is a release; moving it back
        is a rollback."""
        ...

    def get_by_label(self, label: str) -> ReleaseBundle:
        """Raises KeyError for an unknown label, RegistryUnavailable when the backend is down."""
        ...

    def get_by_id(self, bundle_id: str) -> ReleaseBundle: ...

    def label_history(self, label: str) -> list[str]:
        """Bundle ids the label has pointed to, oldest first (the rollback target is [-2])."""
        ...


class InMemoryRegistry:
    """Reference `Registry` for tests. Every `publish_*` and `set_label` appends a `ReleaseEvent`
    (`publish` / `label`) to `log`, stamped with `now()`."""

    def __init__(self, log: ReleaseLog, now: Callable[[], datetime]) -> None:
        raise NotImplementedError

    def publish_prompt(self, name: str, text: str) -> PromptVersion:
        raise NotImplementedError

    def publish_bundle(
        self, prompt: PromptVersion, params: ModelParams, tool_schema_version: str
    ) -> ReleaseBundle:
        raise NotImplementedError

    def set_label(self, label: str, bundle_id: str, actor: str) -> None:
        raise NotImplementedError

    def get_by_label(self, label: str) -> ReleaseBundle:
        raise NotImplementedError

    def get_by_id(self, bundle_id: str) -> ReleaseBundle:
        raise NotImplementedError

    def label_history(self, label: str) -> list[str]:
        raise NotImplementedError


class PostgresRegistry:
    """`Registry` over PostgreSQL (`psycopg`): tables for prompt versions and bundles (insert-only)
    and a label table plus a label-history table. Connection errors become `RegistryUnavailable`.
    Integration-tested only."""

    def __init__(
        self, conn: Connection[TupleRow], log: ReleaseLog, now: Callable[[], datetime]
    ) -> None:
        raise NotImplementedError

    def publish_prompt(self, name: str, text: str) -> PromptVersion:
        raise NotImplementedError

    def publish_bundle(
        self, prompt: PromptVersion, params: ModelParams, tool_schema_version: str
    ) -> ReleaseBundle:
        raise NotImplementedError

    def set_label(self, label: str, bundle_id: str, actor: str) -> None:
        raise NotImplementedError

    def get_by_label(self, label: str) -> ReleaseBundle:
        raise NotImplementedError

    def get_by_id(self, bundle_id: str) -> ReleaseBundle:
        raise NotImplementedError

    def label_history(self, label: str) -> list[str]:
        raise NotImplementedError


class CachedRegistryClient:
    """What the service uses: a read-through cache over a `Registry`.

    `get_by_label` returns the cached bundle while it is younger than `ttl_seconds`; after that it
    refetches. When the registry raises `RegistryUnavailable` it returns the last known bundle for
    that label (even if stale) and only raises when nothing was ever fetched.
    """

    def __init__(self, registry: Registry, ttl_seconds: float, now: Clock) -> None:
        raise NotImplementedError

    def get_by_label(self, label: str) -> ReleaseBundle:
        raise NotImplementedError

    def get_by_id(self, bundle_id: str) -> ReleaseBundle:
        raise NotImplementedError
