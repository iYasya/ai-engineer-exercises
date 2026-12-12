# llm-basics, level 3 — Mini transformer and tokenization report

The level 3 project of the `llm-basics` skill in the tracker.

## Project

A mini transformer in NumPy plus a tokenization report: (1) scaled dot-product and multi-head attention with a causal mask, extending Task 6; (2) a forward pass of GPT-2 small (`gpt2` from Hugging Face, weights loaded into NumPy) whose logits match `transformers` within `atol=1e-3` on a 20-token prompt; (3) a table `tokenizer | language | tokens | tokens_per_word | cost_usd | context_share` for the English paragraph and its Ukrainian translation from Task 1 with at least three tokenizers (for example tiktoken `o200k_base`, `Qwen/Qwen2.5-0.5B` and Claude through the free `count_tokens` endpoint, which needs an API key), with dated prices and context windows; (4) a README with 5–10 sentences on prefill versus decode and on when prompt length matters more than model size, each backed by a number from the table.

**Stack:** NumPy, `tiktoken`, Hugging Face `tokenizers`, the `anthropic` SDK (`count_tokens`, default
model in `config.py`, `claude-opus-5-5`; `count_tokens` is free). `torch` and `transformers` are only
in the optional `reference` extra, used by the logits-match test.

## Scaffold

- `src/llm_internals/attention.py` — `softmax`, `causal_mask`, `scaled_dot_product_attention`,
  `multi_head_attention`.
- `src/llm_internals/config.py` — model id for the Anthropic counter, GPT-2 repo id, `LOGITS_ATOL`
  (1e-3) and `PROMPT_TOKENS` (20).
- `src/llm_internals/layers.py` — `layer_norm`, `gelu`, `linear`, `mlp`.
- `src/llm_internals/gpt2.py` — `Gpt2Config`, `BlockWeights`, `Gpt2Weights`, `decoder_block`,
  `gpt2_forward`.
- `src/llm_internals/weights.py` — `load_gpt2_weights` (Hugging Face to NumPy, lazy imports).
- `src/llm_internals/token_counters.py` — `TokenCounter` protocol and the tiktoken, Hugging Face and
  Anthropic counters.
- `src/llm_internals/report.py` — `Prices`, `load_prices`, `load_paragraphs`, `build_report` (rows carry `tokens_per_word`),
  `render_markdown` (the criterion (3) columns).
- `data/prices.toml` — prices and context windows; you fill in the values and the `as_of` date.
- `data/paragraph_en.txt`, `data/paragraph_uk.txt` — not shipped: you put the Task 1 paragraph and
  its Ukrainian translation there (`load_paragraphs` reads them).
- `tests/conftest.py` — `FakeAnthropicClient`, seeded `rng`, `qkv`, and `tiny_config` / `tiny_weights`
  (random weights for a 2-layer model, no download); these already work.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Two markers are deselected by default (`addopts`): `reference` (downloads GPT-2 weights, needs
`uv sync --extra reference`, run with `uv run pytest -m reference`) and `live` (network: real Anthropic
`count_tokens` with `ANTHROPIC_API_KEY`, and the tiktoken tests, whose first `get_encoding` downloads
the BPE file; run with `uv run pytest -m live`). Hugging Face tokenizer tests stay offline by
training a tiny tokenizer into `tmp_path`.

Deliverables outside the scaffold: the filled report table from (3) pasted into this README with its
prices date, and the 5-10 sentences from (4) on prefill versus decode and on prompt length versus
model size, each citing a number from the table.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
