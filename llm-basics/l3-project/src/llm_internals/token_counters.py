"""Token counters behind one interface, so the report treats them alike."""

from __future__ import annotations

from typing import Protocol

from anthropic import Anthropic

from llm_internals.config import ANTHROPIC_COUNT_MODEL


class TokenCounter(Protocol):
    name: str  # e.g. "tiktoken:o200k_base", "hf:gpt2", "anthropic:claude-opus-5-5"

    def count(self, text: str) -> int: ...

    def pieces(self, text: str) -> list[str]:
        """One string per token, to inspect how rare words are split.

        Byte-level BPE can split one Cyrillic character across two tokens, so a piece is
        decoded from its own bytes with `errors="replace"` and may contain U+FFFD; joining the
        pieces gives the original text only for ASCII input. Counters that cannot expose
        pieces (the API) raise NotImplementedError."""
        ...


class TiktokenCounter:
    """OpenAI-style BPE through `tiktoken.get_encoding(encoding)`.

    The first `get_encoding` call downloads the BPE file and caches it (`TIKTOKEN_CACHE_DIR`),
    so tests that need a real encoding are marked `live`."""

    def __init__(self, encoding: str = "o200k_base") -> None:
        raise NotImplementedError

    name: str

    def count(self, text: str) -> int:
        raise NotImplementedError

    def pieces(self, text: str) -> list[str]:
        raise NotImplementedError


class HfTokenizerCounter:
    """A Hugging Face `tokenizers.Tokenizer`, loaded with `Tokenizer.from_pretrained(repo_id)`
    or from a local `tokenizer.json` path (use the path in tests so nothing is downloaded)."""

    def __init__(self, repo_id_or_path: str) -> None:
        raise NotImplementedError

    name: str

    def count(self, text: str) -> int:
        raise NotImplementedError

    def pieces(self, text: str) -> list[str]:
        raise NotImplementedError


class AnthropicCounter:
    """Counts through `client.messages.count_tokens` (a network call, needs an API key).

    `client` is injected so tests can pass `FakeAnthropicClient` (via `typing.cast`).
    Default model `ANTHROPIC_COUNT_MODEL` from `config.py`.
    `pieces` is not available and raises NotImplementedError.
    """

    def __init__(self, client: Anthropic, model: str = ANTHROPIC_COUNT_MODEL) -> None:
        raise NotImplementedError

    name: str

    def count(self, text: str) -> int:
        raise NotImplementedError

    def pieces(self, text: str) -> list[str]:
        raise NotImplementedError
