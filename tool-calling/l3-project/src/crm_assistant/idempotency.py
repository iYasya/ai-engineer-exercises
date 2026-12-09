"""Idempotency keys for write tools. Implement `IdempotencyStore`."""

from __future__ import annotations


class IdempotencyConflict(Exception):
    """The key was used before with different arguments."""


class IdempotencyStore:
    """Remembers the result of a write per `(user_id, tool, key)`."""

    def get(self, user_id: str, tool: str, key: str, args_hash: str) -> str | None:
        """The stored result for a repeat with the same arguments; `None` for a new key;
        `IdempotencyConflict` when the same key comes with other arguments."""
        raise NotImplementedError

    def put(self, user_id: str, tool: str, key: str, args_hash: str, result: str) -> None:
        raise NotImplementedError
