"""Model access policy: which team's key may call which alias."""

from __future__ import annotations

from team_gateway.keys import VirtualKey


class ModelNotAllowed(Exception):
    """HTTP 403. The message names the alias and lists the aliases the key *may* use."""

    def __init__(self, key_id: str, alias: str, allowed: frozenset[str]) -> None:
        super().__init__(f"model '{alias}' is not allowed for this key; allowed: {sorted(allowed)}")
        self.key_id = key_id
        self.alias = alias
        self.allowed = allowed


def check_model_access(key: VirtualKey, alias: str) -> None:
    """Raise `ModelNotAllowed` unless `alias` is in `key.allowed_models`.

    An unknown alias and a forbidden alias are indistinguishable to the caller only if you
    decide so: document the choice (403 for both avoids leaking which models exist).
    """
    raise NotImplementedError
