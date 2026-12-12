# algorithms, level 3 — Live coding preparation repository

The level 3 project of the `algorithms` skill in the tracker.

## Project

A live coding preparation repository: (1) at least 60 solved problems grouped by the skill's patterns (the 26 from Tasks 1–4 count), each with pytest tests for edge cases (empty input, one element, duplicates, large data) and a time and memory complexity note; (2) a module of AI-flavoured problems: cosine top-k, the LRU cache, the rate limiter and the streaming chunker from Tasks 5–8 plus a new longest-match vocabulary tokenizer, with tests and a `timeit` benchmark table `problem | n | time_ms` in the README; (3) a README with an answer template for the round (clarify, examples, brute force, optimise, test) and a table `pattern | signals | example problem` for every pattern; (4) 5 timed 45-minute mock sessions on unseen NeetCode 150 Mediums, recorded in `retro.md` as in Task 9: the link, time to the first working solution, missed edge cases and what changed in the preparation.

**Stack:** plain Python 3.12 standard library (`collections`, `heapq`, `bisect`, `timeit`), pytest. No LLM or network.

## Scaffold

- `src/liveprep/<pattern>.py` — 15 pattern modules, one per pattern of the skill (two_pointers,
  sliding_window, hashing, binary_search, stack, heap, graph_traversal, union_find,
  topological_sort, intervals, dynamic_programming, backtracking, prefix_sums, linked_lists,
  trees), each with 1-2 stub problems: signature, contract docstring and a `Complexity: TODO` slot
  (a complexity note covers time and memory). `linked_lists` and `trees` also ship working
  `ListNode`/`TreeNode` (and `from_list`/`to_list`) helpers. The stubs are only a start: the 26
  problems you solved in L2 Tasks 1-4 count toward the 60, so move them in and add at least 34
  more, one module section at a time.
- `src/liveprep/ai_problems.py` — `cosine_top_k`, `LRUCache`, `TokenBucket` (injectable clock) and
  `chunk_stream`, which you already built in L2 Tasks 5-8 (reuse that code), plus the new
  longest-match `tokenize`.
- `tests/test_<pattern>.py` — one skipped test per stub (empty, one element, duplicates, large in the
  docstring); `tests/test_ai_problems.py` has problem-specific edge cases (not the generic
  array ones: a cache or a rate limiter has no "duplicates"). When you add a problem, add its
  test the same way.
- `tests/conftest.py` — `FakeClock` and a `clock` fixture (working test infrastructure).
- `benchmarks/bench_ai_problems.py` — a `timeit` benchmark: `BenchRow`, a working `bench` helper,
  and stubs `render_table` (the `problem | n | time_ms` table) and `run_benchmarks` (chosen over
  pytest-benchmark: no extra dependency, and the numbers are for you to read, not a CI gate).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Deliverables outside the scaffold (documents, written by you):
- In this README: the answer template for the round (clarify, examples, brute force, optimise,
  test); the table `pattern | signals | example problem` with a row for every pattern; and the
  benchmark table `problem | n | time_ms` printed by `benchmarks/bench_ai_problems.py`.
- `retro.md`: the 5 timed 45-minute mock sessions on unseen NeetCode 150 Mediums, one entry each:
  the link, time to the first working solution, missed edge cases and what changed in the
  preparation.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
