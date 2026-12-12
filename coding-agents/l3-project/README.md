# coding-agents, level 3 — Issue-to-PR agent

The level 3 project of the `coding-agents` skill in the tracker.

## Project

An issue-to-PR agent on the Claude Agent SDK: (1) given an issue text, the agent in a Docker
container works on a copy of the Task 4 repository (4–5 modules), makes changes, runs the tests and
leaves a local branch with a commit and a PR description (nothing is pushed); (2) a sandbox with no
access to host secrets, a network allowlist (as in Task 5) and hooks that log and block dangerous
commands, with the issue text treated as untrusted; (3) an eval set of 20 tasks (the 10 from Task 6
plus 10 more of the same kind) with hidden tests the agent cannot see, each run 5 times, with a
table of solve rate, pass@1, pass^5, cost per solved task and median time per task; (4) a report
with a table of failure counts by kind (file not found, broke other tests, looped, ran over budget,
no change) and at least one change to the prompt, tools or context confirmed by a rerun of the eval
with before and after numbers. (Paid API, ~$20–60 for the eval runs.)

**Stack:** `claude-agent-sdk` (`query()` with `ClaudeAgentOptions`, `PreToolUse` hooks,
`can_use_tool`; default model `claude-opus-5-5` in `AgentConfig`, the main agent role where quality matters), Docker for the sandbox, pytest.

## Scaffold

- `src/issue_to_pr/models.py` — `Issue`, `Task`, `AgentResult`, `ToolCall`, `Grade`,
  `FailureKind`, `RunRecord` (complete data types).
- `src/issue_to_pr/untrusted.py` — `render_issue`, `build_system_prompt`.
- `src/issue_to_pr/policy.py` — tool allow/deny lists, `check_tool_call`, `AuditLog`,
  `make_pre_tool_use_hook`, `make_post_tool_use_failure_hook`, `make_can_use_tool`.
- `src/issue_to_pr/sandbox.py` — `SandboxConfig`, `build_docker_args`, `egress_rules`,
  `make_disposable_copy`, the `Sandbox` Protocol, a working `FakeSandbox`, `parse_agent_output`,
  `run_task_in_sandbox`.
- `src/issue_to_pr/agent.py` — `AgentConfig`, `build_options`, `extract_result`,
  `IssueToPrAgent.run`; the model stream is a `MessageSource` Protocol, so tests inject messages.
- `src/issue_to_pr/evaluation.py` — `pass_at_k`, `pass_hat_k`, `run_eval`, `summarize` (solve rate = pass@1, pass^k, cost per solved task, median time per
  task), the `HiddenTestRunner` Protocol.
- `src/issue_to_pr/report.py` — `classify_failure`, `failure_counts` (the failure table), `compare`.
- `Dockerfile`, `egress-allowlist.txt` — skeletons with TODOs.
- `.github-workflow.example.yml` — GitHub only runs workflows from the root `.github/workflows/`;
  copy it there and set `working-directory: coding-agents/l3-project` to wire it.
- `tests/conftest.py` — working fakes: `scripted_source` (replays SDK messages), `result_message`,
  `assistant_text`, `FakeGrader` (scripted hidden-test outcomes), `make_result`, issue fixtures.
- `tests/test_*.py` — a test plan covering all four criteria (the table of criterion 3 is `summarize`, the table of
  criterion 4 is `failure_counts`); every test is skipped until you
  write it. `tests/test_integration.py` holds the Docker and real-API tests.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it. Tests never use the network, Docker or a real model. Tests marked `integration`
(real container) or `live` (real API, costs money) are deselected by default; run them with
`uv run pytest -m integration` or `-m live`.

Deliverables outside the scaffold: the 20 eval tasks (the 10 from Task 6 plus 10 more, as fixture copies of the Task 4 repository with hidden tests) and
the written failure report with the before and after eval numbers.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
