"""Rendering with a chat template and the loss mask (-100 everywhere except assistant tokens)."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol

from sft_pipeline.models import Message

IGNORE_INDEX = -100


class ChatTokenizer(Protocol):
    """The slice of a Hugging Face tokenizer the pipeline needs (a real `PreTrainedTokenizerBase`
    satisfies it; tests use `FakeTokenizer`)."""

    eos_token: str

    def apply_chat_template(
        self,
        conversation: Sequence[dict[str, str]],
        *,
        tokenize: bool = False,
        add_generation_prompt: bool = False,
    ) -> str: ...

    def encode(self, text: str, *, add_special_tokens: bool = False) -> list[int]: ...

    def convert_ids_to_tokens(self, ids: list[int]) -> list[str]: ...


@dataclass(frozen=True)
class MaskedExample:
    input_ids: list[int]
    labels: list[int]  # same length as input_ids; -100 outside assistant tokens


def render(tokenizer: ChatTokenizer, messages: Sequence[Message]) -> str:
    """`apply_chat_template(tokenize=False, add_generation_prompt=False)` on the messages.
    Raises `ValueError` if an assistant reply is not followed by the end-of-turn token."""
    raise NotImplementedError


def build_labels(tokenizer: ChatTokenizer, messages: Sequence[Message]) -> MaskedExample:
    """Tokenise the rendered dialogue; labels equal `input_ids` on assistant reply tokens
    (including the end-of-turn/EOS token that closes each reply) and `IGNORE_INDEX` elsewhere
    (system, user, role markers). Do it by hand, not with TRL's `assistant_only_loss`."""
    raise NotImplementedError


def render_masked(tokenizer: ChatTokenizer, messages: Sequence[Message]) -> str:
    """Human-readable view: one line per token, `token<TAB>id<TAB>label-or-MASK`, so a reader
    can see that only assistant tokens plus the closing EOS are counted."""
    raise NotImplementedError
