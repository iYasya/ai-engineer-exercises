# video-generation, level 3 — Image-to-video ad clip service

The level 3 project of the `video-generation` skill in the tracker.

## Project

An image-to-video service for short ad clips: (1) the API takes an image and a motion prompt, queues a
job and returns a job id, the status is available by polling or webhook, and jobs survive a worker
restart; (2) for every clip the model and its revision, seed, frame count, fps and parameters are
stored, and the result is reproduced from that metadata in the same environment (library versions, GPU,
dtype), checked by per-frame similarity to the original; (3) prompts and input images pass a safety
check (in particular, real people without confirmed consent are blocked), blocked cases are logged, and
outputs carry a C2PA manifest or metadata marking them as AI-generated; (4) a report compares generation
time, cost per second of video and the CLIP consistency of neighbouring frames (plus peak VRAM for
self-hosted configurations) for two configurations (for example, an open model on an own GPU versus a
hosted video API).

**Stack:** FastAPI, pydantic, numpy, Pillow (upload validation); `diffusers` (CogVideoX-I2V or Wan I2V) with CLIP via `transformers`
in the optional `gpu` extra; C2PA via the optional `provenance` extra; a hosted video API of your choice.

## Scaffold

- `src/ad_clips/models.py` — `Job`, `JobStatus`, `ClipRequest`, `GenerationParams`, `ClipMetadata`,
  `EnvironmentInfo`, `GeneratedClip`.
- `src/ad_clips/generator.py` — the `VideoGenerator` Protocol; `FakeVideoGenerator` (deterministic, with
  `delay` and `fail_next`; test infrastructure, already working); stubs `DiffusersGenerator`,
  `HostedApiGenerator`.
- `src/ad_clips/jobs.py` — the `JobStore` Protocol; `InMemoryJobStore` (working fake with
  `simulate_restart()`; it is not durable); stub `SqliteJobStore` (stdlib `sqlite3`).
- `src/ad_clips/worker.py` — `Worker.recover` and `Worker.run_once` (safety, generation, time limit,
  encoding, webhook).
- `src/ad_clips/encoding.py` — the `VideoEncoder` Protocol (`encode`, `decode`); `FakeVideoEncoder`
  (working, not a real container, so worker tests need no ffmpeg; `decode` restores the frames
  exactly); stub `Mp4Encoder` (imageio-ffmpeg + provenance).
- `src/ad_clips/notify.py` — the `WebhookNotifier` Protocol; `RecordingNotifier` (working fake);
  stub `HttpWebhookNotifier` (httpx).
- `src/ad_clips/api.py` — `create_app` (submit, poll, webhook).
- `src/ad_clips/safety.py` — `SafetyChecker` stub; real-model stubs `ModelImageAnalyzer` and
  `ModelPromptModerator`; `FakeImageAnalyzer`, `FakePromptModerator` and `InMemoryBlockLog`
  (working fakes).
- `src/ad_clips/provenance.py` — `embed_provenance`, `read_provenance`.
- `src/ad_clips/reproduce.py` — environment capture, frame similarity, `reproduce_and_check`.
- `src/ad_clips/consistency.py` — neighbouring-frame similarity; `FakeFrameEmbedder` (working fake);
  stub `ClipEmbedder`.
- `src/ad_clips/report.py` — `ConfigRun`, `cost_per_video_second`, `summarise`, `render_report`. Prices
  are explicit inputs; the scaffold has no defaults.
- `tests/conftest.py` — fixtures (`params`, `generator`, `store`, `block_log`, `analyzers`, `make_job`).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.
Not in the scaffold: the written comparison of the two configurations (the report text itself) and the
choice of vendor.

Heavy dependencies (`torch`, `diffusers`, `transformers`) live in the `gpu` extra, so a plain `uv sync`
works on macOS without them; import them lazily inside methods. The lock covers the extras
(`uv sync --extra gpu` on a CUDA machine). Tests marked `gpu` (model downloads, a CUDA GPU) and `live`
(a hosted API with credentials) are deselected by default (`addopts`); run them with `-m gpu` or `-m live`.

A CI workflow would live at the repo root `.github/workflows/`, because GitHub only runs workflows there;
this project needs none beyond the checks below.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
