# video-generation, level 3 — Image-to-video ad clip service

The level 3 project of the `video-generation` skill in the tracker.

## Project

An image-to-video service for short ad clips from the product scenes of the image-generation project: (1) the API takes an image and a motion prompt, queues a job and returns a job id, the status (queued, running, succeeded, failed, blocked) is available by polling or webhook, jobs survive a worker restart, and a job over the time limit becomes failed; (2) for every clip the model and its revision, seed, frame count, fps and parameters are stored, and in the same environment (library versions, GPU, dtype) the clip is reproduced from that metadata with mean per-frame SSIM ≥ 0.99 to the original; (3) prompts and input images pass a safety check (a detected face without a consent flag is blocked), blocked cases are logged without the image or the prompt, and outputs carry a C2PA manifest or metadata marking them as AI-generated; (4) a README table config | generation time | cost per second of video | min and mean neighbouring-frame CLIP similarity | peak VRAM (self-hosted only) over 5 image+prompt pairs compares LTX-Video image-to-video (as in task 4) on a rented GPU with one hosted video API. (Rented GPU ~$0.5-1/h, ~$2; paid video API ~$0.10-0.40 per second of video, ~$3-10.)

**Stack:** FastAPI, pydantic, numpy, Pillow (upload validation), httpx2 (webhooks; pydantic's fork of httpx, `import httpx2`); `diffusers` (LTX-Video, `LTXImageToVideoPipeline`) with CLIP via `transformers`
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
  stub `HttpWebhookNotifier` (httpx2).
- `src/ad_clips/api.py` — `create_app` (submit, poll, webhook).
- `src/ad_clips/safety.py` — `SafetyChecker` stub; real-model stubs `ModelImageAnalyzer` and
  `ModelPromptModerator`; `FakeImageAnalyzer`, `FakePromptModerator` and `InMemoryBlockLog`
  (working fakes).
- `src/ad_clips/provenance.py` — `embed_provenance`, `read_provenance`.
- `src/ad_clips/reproduce.py` — environment capture, frame similarity, `reproduce_and_check` (default threshold 0.99, mean per-frame SSIM).
- `src/ad_clips/consistency.py` — neighbouring-frame similarity; `FakeFrameEmbedder` (working fake);
  stub `ClipEmbedder`.
- `src/ad_clips/report.py` — `ConfigRun`, `cost_per_video_second`, `summarise` (min and mean
  neighbouring-frame similarity), `render_report` (the table config | generation time | cost per
  second of video | min and mean neighbouring-frame CLIP similarity | peak VRAM). Prices are explicit
  inputs; the scaffold has no defaults.
- `tests/conftest.py` — fixtures (`params`, `generator`, `store`, `block_log`, `analyzers`, `make_job`).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.
Deliverables outside the scaffold: the README table itself (5 image+prompt pairs, LTX-Video on a rented
GPU versus one hosted video API) with your caveats, and the choice of the hosted vendor.

Heavy dependencies (`torch`, `diffusers`, `transformers`) live in the `gpu` extra, so a plain `uv sync`
works on macOS without them; import them lazily inside methods. The lock covers the extras
(`uv sync --extra gpu` on a CUDA machine). Tests marked `gpu` (model downloads, a CUDA GPU) and `live`
(a hosted API with credentials) are deselected by default (`addopts`); run them with `-m gpu` or `-m live`.

A CI workflow would live at the repo root `.github/workflows/`, because GitHub only runs workflows there;
this project needs none beyond the checks below.

Done when no test is skipped and all checks below pass.

```bash
uv lock --check
uv sync
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
