# ai-governance, level 3 — Governance pack

The level 3 project of the `ai-governance` skill in the tracker.

## Project

A governance pack for a company launching 3 AI solutions (for example, an HR screening assistant,
a customer chatbot and an internal coding assistant): (1) an inventory with EU AI Act
classification, roles and application dates, checked against the official text and Commission
guidance; (2) a risk register with owners, controls and links to evidence for each solution; (3) a
system card and a human oversight design for the riskiest solution; (4) an AI policy (acceptable
use including model licences and labelling AI-generated content, an approval process for new use
cases, incident reporting) mapped to the NIST AI RMF functions, with a gap list against the
ISO/IEC 42001 requirements.

**Stack:** Python, pydantic, pytest. No LLM and no network.

## Scaffold

This project is mostly documents. Only the machine-checkable parts are scaffolded.

- `src/governance_pack/models.py` — pydantic models: inventory entry, obligation, risk, control,
  evidence, NIST action, ISO gap, `GovernancePack`, `Finding`.
- `src/governance_pack/loader.py` — `load_pack` (JSON to `GovernancePack`).
- `src/governance_pack/checks.py` — `check_inventory`, `residual_score`, `check_risk_register`,
  `check_nist_mapping`, `check_pack`.
- `tests/conftest.py` — working `make_pack()` builders (invented, internally consistent test data)
  and an `evidence_root` fixture.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Deliverables outside the scaffold (write them yourself): the filled-in pack JSON, the system card,
the human oversight design and the AI policy text. Application dates and the classification of each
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
