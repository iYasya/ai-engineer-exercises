# algorithms, level 3 — Live coding preparation repository

The level 3 project of the `algorithms` skill in the tracker.

## Project

A live coding preparation repository: (1) 60+ solved problems grouped by pattern, each with pytest
tests for edge cases (empty input, one element, duplicates, large data) and a complexity note; (2) a
separate module of AI-flavoured problems (cosine top-k, a tokenizer, an LRU cache, a rate limiter, a
streaming chunker) with tests and a benchmark; (3) a README with an answer template for the round
(clarify, examples, brute force, optimise, test) and a pattern table with the signals that identify
each one; (4) 5 timed 45-minute mock sessions with written retros: time to the first working
solution, missed edge cases and what changed in the preparation.

**Stack:** plain Python 3.12 standard library (`collections`, `heapq`, `bisect`, `timeit`), pytest. No LLM or network.

## Scaffold

- `src/liveprep/<pattern>.py` — 15 pattern modules (two_pointers, sliding_window, hashing,
  binary_search, stack, heap, graph_traversal, graphs, intervals, dynamic_programming, backtracking,
  tries, prefix_sums, linked_lists, trees), each with 2 stub problems: signature, contract docstring
  and a `Complexity: TODO` slot. `linked_lists` and `trees` also ship working `ListNode`/`TreeNode`
  (and `from_list`/`to_list`) helpers. That is 30 stubs; you add the rest up to 60+, one module
  section at a time.
- `src/liveprep/ai_problems.py` — `cosine_top_k`, `tokenize`, `LRUCache`, `TokenBucket` (injectable
  clock), `chunk_stream`.
- `tests/test_<pattern>.py` — one skipped test per stub (empty, one element, duplicates, large in the
  docstring); `tests/test_ai_problems.py` adds problem-specific tests. When you add a problem, add its
  test the same way.
- `tests/conftest.py` — `FakeClock` and a `clock` fixture (working test infrastructure).
- `benchmarks/bench_ai_problems.py` — a `timeit` benchmark stub (chosen over pytest-benchmark: no
  extra dependency, and the numbers are for you to read, not a CI gate).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Deliverables outside the scaffold (documents, written by you): the README answer template and pattern
table, and the 5 mock-session retros.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
