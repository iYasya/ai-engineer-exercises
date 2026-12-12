"""Fixtures for the tests. Everything here is small and offline."""

from __future__ import annotations

import numpy as np
import pytest

from llm_internals.attention import Array
from llm_internals.gpt2 import BlockWeights, Gpt2Config, Gpt2Weights

EN_TEXT = "The quick brown fox jumps over the lazy dog."
UK_TEXT = "Швидка руда лисиця перестрибує через ледачого собаку."


class _Count:
    def __init__(self, input_tokens: int) -> None:
        self.input_tokens = input_tokens


class _Messages:
    def __init__(self, owner: FakeAnthropicClient) -> None:
        self._owner = owner

    def count_tokens(self, *, model: str, messages: list[dict[str, str]]) -> _Count:
        self._owner.calls.append(messages[0]["content"])
        return _Count(self._owner.tokens)


class FakeAnthropicClient:
    """Stands in for `anthropic.Anthropic` (pass it as `cast(Anthropic, fake)`);
    `messages.count_tokens` returns a fixed count and records the texts it was asked about in
    `calls`."""

    def __init__(self, tokens: int = 12) -> None:
        self.tokens = tokens
        self.calls: list[str] = []
        self.messages = _Messages(self)


@pytest.fixture
def fake_anthropic() -> FakeAnthropicClient:
    return FakeAnthropicClient()


@pytest.fixture
def rng() -> np.random.Generator:
    return np.random.default_rng(0)


@pytest.fixture
def qkv(rng: np.random.Generator) -> tuple[Array, Array, Array]:
    """Random q, k, v for 4 tokens and head size 8."""
    return tuple(rng.normal(size=(4, 8)) for _ in range(3))  # type: ignore[return-value]


@pytest.fixture
def tiny_config() -> Gpt2Config:
    return Gpt2Config(n_layers=2, n_heads=2, d_model=8, n_positions=16, vocab_size=32)


@pytest.fixture
def tiny_weights(rng: np.random.Generator, tiny_config: Gpt2Config) -> Gpt2Weights:
    """Random weights for a 2-layer model, for shape and causality tests (no download)."""
    d = tiny_config.d_model

    def r(*shape: int) -> Array:
        return rng.normal(scale=0.1, size=shape)

    block = BlockWeights(
        ln1_gain=np.ones(d), ln1_bias=np.zeros(d),
        attn_qkv_w=r(d, 3 * d), attn_qkv_b=np.zeros(3 * d),
        attn_out_w=r(d, d), attn_out_b=np.zeros(d),
        ln2_gain=np.ones(d), ln2_bias=np.zeros(d),
        mlp_fc_w=r(d, 4 * d), mlp_fc_b=np.zeros(4 * d),
        mlp_proj_w=r(4 * d, d), mlp_proj_b=np.zeros(d),
    )  # fmt: skip
    return Gpt2Weights(
        token_embedding=r(tiny_config.vocab_size, d),
        position_embedding=r(tiny_config.n_positions, d),
        blocks=[block] * tiny_config.n_layers,
        final_ln_gain=np.ones(d),
        final_ln_bias=np.zeros(d),
    )
