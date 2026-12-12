# ai-governance, level 3 — Governance pack

The level 3 project of the `ai-governance` skill in the tracker.

## Project

A governance pack for a company launching 3 AI solutions: an HR screening assistant (fictional), the PII-safe ticket gateway from the llm-data-privacy project as the customer chatbot, and the Document Extractor from the structured-output L3: (1) an inventory (the 8 entries from Task 1 plus these 3) with the EU AI Act classification and the article that drives it, the company's role and the date each obligation applies, checked against the official text and the Commission's current timeline; (2) a risk register with 10+ risks per solution, each with likelihood and impact 1–5, an owner, controls and residual risk, where every technical control links to a file in your repos (an eval report, a test, a log) or is marked "no evidence"; (3) a system card and a human oversight design for the riskiest solution (the one with the highest residual risk); (4) an AI policy (acceptable use including model licences and labelling AI-generated content, an approval process for new use cases, incident reporting) mapped to the NIST AI RMF functions with at least 2 actions per function, and an ISO/IEC 42001 gap table `clause | requirement | status | gap | action` for clauses 4–10.

**Stack:** Python, pydantic, pytest. No LLM and no network.

## Scaffold

This project is mostly documents. Only the machine-checkable parts are scaffolded.

- `src/governance_pack/models.py` — pydantic models: inventory entry, obligation, risk, control,
  evidence, NIST action, ISO gap, `GovernancePack`, `Finding`.
- `src/governance_pack/loader.py` — `load_pack` (JSON to `GovernancePack`).
- `src/governance_pack/checks.py` — `check_inventory`, `residual_score`, `check_risk_register`,
  `check_nist_mapping`, `check_pack`.
- `tests/conftest.py` — working `make_pack()` builders (invented, internally consistent test data:
  eleven inventory entries, ten risks per solution) and an `evidence_root` fixture.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Deliverables outside the scaffold (write them yourself): the filled-in pack JSON, the system card,
the human oversight design and the AI policy text. The evidence root for `check_risk_register` is
your checkout of your own repos (the llm-data-privacy gateway, the structured-output Document
Extractor); evidence paths in the pack are relative to it. Application dates and the classification of each
use case come from the official text and the Commission timeline, not from this scaffold.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
