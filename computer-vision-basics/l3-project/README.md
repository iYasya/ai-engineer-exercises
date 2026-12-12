# computer-vision-basics, level 3 — Marketplace product-photo checker

The level 3 project of the `computer-vision-basics` skill in the tracker.

## Project

A product-photo checking service for a marketplace: (1) a category classifier fine-tuned from timm
with a train/val/test split by seller (not by individual photo), with test macro F1 reported in the
README; (2) a detector finds the product and watermarks, with mAP@0.5:0.95 on a held-out set
recorded; (3) an HTTP endpoint applies the same preprocessing as training (checked by a
tensor-equality test), honours EXIF orientation and returns boxes in the original image's
coordinates; (4) an error-analysis report shows the 20 worst examples grouped by cause.

**Stack:** timm, torchvision, PyTorch and torchmetrics (optional `vision` extra), Pillow for decoding
and EXIF, FastAPI for the endpoint. No LLM. The dataset is yours (photos grouped by seller, with
category labels and product/watermark boxes); the annotation format is your choice.

## Scaffold

- `src/photo_checker/models.py` — `Box` (`xyxy`), `Detection`, `ClassPrediction`, `PhotoRecord`,
  `Split`, `DetectorScores`, `ErrorCause`, `ErrorExample`, and the pydantic `CheckResponse`.
- `src/photo_checker/splitting.py` — `split_by_seller`, `assert_no_seller_leakage`.
- `src/photo_checker/preprocessing.py` — `PreprocessSpec`, `ResizeInfo`, `load_image` (EXIF-aware),
  `preprocess` (the one function training and serving share).
- `src/photo_checker/coords.py` — `to_original_coords`, `iou`.
- `src/photo_checker/inference.py` — `Classifier` / `Detector` Protocols, the real adapters
  `load_classifier` / `load_detector` (from the training checkpoints) and `PhotoChecker.check`.
- `src/photo_checker/api.py` — `create_app` (`POST /check`).
- `src/photo_checker/training.py` — `ClassifierConfig`, `macro_f1`, `PhotoDataset` (the training
  data path the tensor-equality test compares with serving), `train_classifier`, `train_detector`.
- `src/photo_checker/evaluation.py` — `evaluate_detector` (torchmetrics), `classify_error`,
  `collect_errors` (classifier and detector errors of one photo), `worst_examples`, `render_report`.
- `src/photo_checker/fakes.py` — working `FakeClassifier` and `FakeDetector` (deterministic; they
  keep the `last_batch` they were fed).
- `tests/conftest.py` — working fixtures: `make_jpeg` (generated JPEG, optional EXIF orientation),
  `checker` (built from the fakes), `seller_records` (60 photos, 12 sellers).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

torch, torchvision, timm and torchmetrics are in the optional `vision` extra, so plain `uv sync`
works without them (stubs import them lazily or under `TYPE_CHECKING`). Install them with
`uv sync --extra vision`; the lock does not pin a CUDA build. Tests marked `heavy` need that extra
and `live` tests need real pretrained weights from the network; both are deselected by default
(`uv run pytest -m heavy`).

torchmetrics `MeanAveragePrecision` also needs a COCO backend that is not in the lock (the scaffold
was locked offline): add it with `uv add --optional vision pycocotools` (or `faster-coco-eval` and
`backend="faster_coco_eval"`) before you implement `evaluate_detector`.

Outside the scaffold (deliverables you write): the test macro F1 and held-out mAP@0.5:0.95 in this
README, the training data and annotations, and the error-analysis report (`render_report` produces
it).

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
