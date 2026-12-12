# ai-ux, level 3 — Reply-Draft Assistant for a Helpdesk

The level 3 project of the `ai-ux` skill in the tracker.

## Project

A reply-draft assistant inside a helpdesk app: (1) answers stream, Stop cancels the provider request,
and loading and error states are explicit; (2) every draft shows the sources it used and can be edited
before sending, and nothing is sent without an explicit user action; (3) any applied AI change can be
reverted with undo; (4) 4 failure modes (timeout, refusal, guardrail, empty retrieval) are tested end
to end, and none leaves the user at a dead end.

**Stack:** Python backend, `anthropic` Messages API streaming (default model `claude-opus-5-5`), pydantic.
The scaffold covers the backend contract that the UI renders (stream events, failure states, sources,
undo); the browser UI, the HTTP/SSE route and the empty-state copy are yours to add (for an HTTP
layer add FastAPI or similar as a dependency).

## Scaffold

- `src/reply_drafter/models.py` — `Ticket`, `Source`, `Draft`, `DraftStatus`, `StreamState`,
  `FailureKind`, `NextStep`, `FailureState` and the stream events (`StreamEvent` union).
- `src/reply_drafter/errors.py` — `ProviderTimeout`, `ProviderRefusal`, `GuardrailBlocked`,
  `NoSourcesFound`, `NotConfirmed`.
- `src/reply_drafter/ports.py` — Protocols: `DraftModel`, `Retriever`, `Guardrail`, `Helpdesk`,
  `DraftStore`.
- `src/reply_drafter/fakes.py` — `ScriptedDraftModel` (scripted chunks, pauses, errors; counts closed
  streams), `FakeRetriever`, `FakeGuardrail`, `FakeHelpdesk` (records the outbox), `InMemoryDraftStore`
  and a small `KB` (test infrastructure, already working).
- `src/reply_drafter/service.py` — `DraftService`: `stream_draft`, `edit_draft`, `apply_ai_change`,
  `diff_preview`, `undo`, `send_draft`.
- `src/reply_drafter/anthropic_model.py` — `AnthropicDraftModel`, the real `DraftModel` on the
  streaming Messages API (stub; offline tests in `tests/test_anthropic_model.py` use a mocked
  HTTP transport, the live test uses the real API).
- `src/reply_drafter/failures.py` — `failure_state`.
- `src/reply_drafter/sse.py` — `encode_sse`.
- `tests/conftest.py` — `build_service` fixture (service + scripted model), `helpdesk`, `store`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `test_live.py` is marked
  `live` and deselected by default (`uv run pytest -m live` with `ANTHROPIC_API_KEY`).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if
your design needs it. Outside the scaffold: the empty-state copy and the 5-user test notes.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
