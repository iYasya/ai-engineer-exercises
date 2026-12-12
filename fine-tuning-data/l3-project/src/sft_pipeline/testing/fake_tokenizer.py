"""Deterministic stand-in for a Hugging Face tokenizer (test infrastructure, already working).

ChatML-like template: `<|im_start|>{role}\\n{content}<|im_end|>\\n`, EOS is `<|im_end|>`.
Tokens are whitespace-separated pieces; the special markers are single tokens; ids come from a
growing vocabulary. No network, no downloads."""

from __future__ import annotations

import re
from collections.abc import Sequence

IM_START = "<|im_start|>"
IM_END = "<|im_end|>"
_TOKEN_RE = re.compile(r"<\|im_start\|>|<\|im_end\|>|\n|[^\s<]+|<")


class FakeTokenizer:
    eos_token = IM_END

    def __init__(self) -> None:
        self._vocab: dict[str, int] = {}

    def apply_chat_template(
        self,
        conversation: Sequence[dict[str, str]],
        *,
        tokenize: bool = False,
        add_generation_prompt: bool = False,
    ) -> str:
        if tokenize:
            raise NotImplementedError("the fake renders text only")
        out = "".join(f"{IM_START}{m['role']}\n{m['content']}{IM_END}\n" for m in conversation)
        return out + f"{IM_START}assistant\n" if add_generation_prompt else out

    def encode(self, text: str, *, add_special_tokens: bool = False) -> list[int]:
        return [self._vocab.setdefault(t, len(self._vocab)) for t in _TOKEN_RE.findall(text)]

    def convert_ids_to_tokens(self, ids: list[int]) -> list[str]:
        inverse = {i: t for t, i in self._vocab.items()}
        return [inverse[i] for i in ids]
