# image-generation, level 3 — Scene generation for product photos

The level 3 project of the `image-generation` skill in the tracker.

## Project

A scene-generation service for product photos: (1) the API takes a product photo and a scene
description and generates the background via inpainting or ControlNet, while product pixels inside
the mask stay unchanged (checked by a pixel-difference test); (2) for every image the model and its
revision, LoRA, seed and parameters are stored, and the result is reproduced from that metadata in
the same environment; (3) prompts and generated images pass a safety classifier, blocked cases are
logged, and outputs carry a C2PA manifest or metadata marking them as AI-generated; (4) a report
compares p50/p95 latency, cost per image and CLIPScore for two configurations (for example, the
full step count versus a distilled few-step model).

**Stack:** `diffusers` (SDXL inpainting / ControlNet, LoRA), `torchmetrics` `CLIPScore`, FastAPI,
Pillow, pydantic. The heavy libraries live in the optional `diffusion` extra.

## Scaffold

- `src/scene_studio/models.py` — pydantic models: request, params, model ref, record, verdict, report row.
- `src/scene_studio/ports.py` — Protocols: `Inpainter`, `SafetyClassifier`, `ClipScorer`, `RecordStore`, `BlockLog`, `Clock`.
- `src/scene_studio/fakes.py` — working fakes (test infrastructure): `FakeInpainter` (seeded, deliberately
  perturbs product pixels like a VAE round trip), `KeywordSafety`, `FakeClipScorer`, `MemoryStore`,
  `MemoryBlockLog`, `FixedClock`, `image_sha256`.
- `src/scene_studio/compositing.py` — `composite_keep_product`, `product_pixel_diff`.
- `src/scene_studio/safety.py` — `SafetyGate`, `ContentBlockedError`.
- `src/scene_studio/provenance.py` — AI-generated marking (PNG metadata; C2PA is an optional upgrade).
- `src/scene_studio/service.py` — `SceneService.generate` and `reproduce`.
- `src/scene_studio/api.py` — `create_app` (FastAPI).
- `src/scene_studio/report.py` — percentile, cost per image, `measure_config` (latency and CLIPScore
  of one configuration), report rows and markdown.
- `src/scene_studio/diffusers_backend.py` — real `DiffusersInpainter`, CLIPScore adapter and
  `TransformersSafetyClassifier` (lazy heavy imports).
- `tests/conftest.py` — `photo`, `mask`, `request_`, `store`, `block_log`, `service` fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.
The written comparison report and the notes on C2PA signing are deliverables outside the scaffold.

Markers: `heavy` (needs the `diffusion` extra and a GPU) and `live` (real hosted API) are deselected
by default via `addopts`; run them with `uv sync --extra diffusion` and `uv run pytest -m heavy`.
The lock file includes the `diffusion` extra (it resolves on macOS); `uv sync` does not install it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
