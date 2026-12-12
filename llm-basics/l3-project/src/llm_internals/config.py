"""Model ids and fixed experiment settings, kept out of the call sites."""

from __future__ import annotations

# Model whose tokenizer the Anthropic counter measures. `messages.count_tokens` is free and does
# not generate text, so this is the main Claude model (`claude-opus-5-5`), not a bulk-role model.
ANTHROPIC_COUNT_MODEL = "claude-opus-5-5"

# The reference model the NumPy forward pass must match (Hugging Face repo id) and the tolerance.
GPT2_REPO_ID = "gpt2"
LOGITS_ATOL = 1e-3
PROMPT_TOKENS = 20
