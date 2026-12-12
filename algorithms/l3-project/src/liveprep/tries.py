"""Tries: prefix lookups."""

from __future__ import annotations


class Trie:
    """Prefix tree over str keys. Complexity: TODO."""

    def insert(self, word: str) -> None:
        """Add `word` to the trie.

        Complexity: TODO time O(?), space O(?).
        """
        raise NotImplementedError

    def starts_with(self, prefix: str) -> bool:
        """True if any inserted word has this prefix (the empty prefix matches iff the trie
        is non-empty).

        Complexity: TODO time O(?), space O(?).
        """
        raise NotImplementedError
