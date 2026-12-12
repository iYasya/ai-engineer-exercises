# llm-basics, level 3 — Mini transformer and tokenization report

The level 3 project of the `llm-basics` skill in the tracker.

## Project

A mini transformer in NumPy plus a tokenization report: scaled dot-product and multi-head attention
with a causal mask, a forward pass of a tiny decoder-only model with pretrained weights (e.g. GPT-2
from Hugging Face) checked to match `transformers` logits within float tolerance; a comparison of at
least three tokenizers on the same Ukrainian and English text (token count, cost at current prices,
effect on the context window); a README with conclusions on prefill/decode and on when prompt length
matters more than model size.

**Stack:** NumPy, `tiktoken`, Hugging Face `tokenizers`, the `anthropic` SDK (`count_tokens`, default
model `claude-opus-5-5`). `torch` and `transformers` are only in the optional `reference` extra, used by the logits-match test.

## Scaffold

- `src/llm_internals/attention.py` — `softmax`, `causal_mask`, `scaled_dot_product_attention`,
  `multi_head_attention`.
- `src/llm_internals/layers.py` — `layer_norm`, `gelu`, `linear`, `mlp`.
- `src/llm_internals/gpt2.py` — `Gpt2Config`, `BlockWeights`, `Gpt2Weights`, `decoder_block`,
  `gpt2_forward`.
- `src/llm_internals/weights.py` — `load_gpt2_weights` (Hugging Face to NumPy, lazy imports).
- `src/llm_internals/token_counters.py` — `TokenCounter` protocol and the tiktoken, Hugging Face and
  Anthropic counters.
- `src/llm_internals/report.py` — `Prices`, `load_prices`, `build_report`, `render_markdown`.
- `data/prices.toml` — prices and context windows; you fill in the values and the `as_of` date.
- `tests/conftest.py` — `FakeAnthropicClient`, seeded `rng`, `qkv`, and `tiny_config` / `tiny_weights`
  (random weights for a 2-layer model, no download); these already work.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Two markers are deselected by default (`addopts`): `reference` (downloads GPT-2 weights, needs
`uv sync --extra reference`, run with `uv run pytest -m reference`) and `live` (network: real Anthropic
`count_tokens` with `ANTHROPIC_API_KEY`, and the tiktoken tests, whose first `get_encoding` downloads
the BPE file; run with `uv run pytest -m live`). Hugging Face tokenizer tests stay offline by
training a tiny tokenizer into `tmp_path`.

Deliverables outside the scaffold: the README conclusions on prefill/decode and on prompt length versus
model size.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
