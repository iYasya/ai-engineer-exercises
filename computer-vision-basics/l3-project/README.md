# computer-vision-basics, level 3 — Pet listing photo checker

The level 3 project of the `computer-vision-basics` skill in the tracker.

## Project

A listing-photo checker for a pet marketplace: (1) a breed classifier fine-tuned from timm `resnet50` on Oxford-IIIT Pets (37 breeds; a stratified val split taken from trainval, the official test split untouched), with test macro F1 in a README table next to the linear-probe baseline from task 2; (2) the pretrained `fasterrcnn_resnet50_fpn_v2` from task 5 finds the animal, and the service rejects a photo with no cat or dog above a score threshold; mAP@0.5:0.95 and per-class AP for cat and dog on the COCO val2017 images that contain those classes are recorded in the README; (3) an HTTP endpoint applies the same preprocessing as training (checked by a tensor-equality test), honours EXIF orientation and returns the breed and boxes in the original image's coordinates; (4) an error-analysis report shows the 20 worst test examples (wrong breed with the highest confidence, missed or extra animal) grouped by cause, with a count per cause. Training runs on a free Colab/Kaggle T4 or `mps` (about 1 h).

**Stack:** timm, torchvision, PyTorch and torchmetrics (optional `vision` extra), Pillow for decoding
and EXIF, FastAPI for the endpoint. No LLM. Datasets: [Oxford-IIIT Pets](https://www.robots.ox.ac.uk/~vgg/data/pets/)
(classifier; official trainval/test lists) and COCO val2017 (detector evaluation on the images with
cats or dogs). Downloads are manual and never run by the tests. The detector is not trained here.

## Scaffold

- `src/photo_checker/models.py` — `Box` (`xyxy`), `Detection`, `ClassPrediction`, `PhotoRecord` (breed, species),
  `DetectionSample` (a COCO image), `Split`, `DetectorScores`, `ErrorCause`, `ErrorExample`, and the pydantic `CheckResponse`.
- `src/photo_checker/splitting.py` — `pets_splits` (stratified val from trainval, official test untouched).
- `src/photo_checker/datasets.py` — `load_pets` (official lists) and `load_coco_cat_dog` (val2017 images with cats or dogs).
- `src/photo_checker/preprocessing.py` — `PreprocessSpec`, `ResizeInfo`, `load_image` (EXIF-aware),
  `preprocess` (the one function training and serving share).
- `src/photo_checker/coords.py` — `to_original_coords`, `iou`.
- `src/photo_checker/inference.py` — `Classifier` / `Detector` Protocols, the real adapters
  `load_classifier` (from the training checkpoint) / `load_detector` (wraps the pretrained torchvision
  model, cat and dog only), `NoAnimalError` and `PhotoChecker.check`.
- `src/photo_checker/api.py` — `create_app` (`POST /check`).
- `src/photo_checker/training.py` — `ClassifierConfig`, `macro_f1`, `PhotoDataset` (the training
  data path the tensor-equality test compares with serving), `train_classifier`.
- `src/photo_checker/evaluation.py` — `evaluate_detector` (torchmetrics), `classify_error`,
  `collect_errors` (classifier and detector errors of one photo), `worst_examples`, `render_report`.
- `src/photo_checker/fakes.py` — working `FakeClassifier` and `FakeDetector` (deterministic; they
  keep the `last_batch` they were fed).
- `tests/conftest.py` — working fixtures: `make_jpeg` (generated JPEG, optional EXIF orientation),
  `checker` (built from the fakes), `pet_records` (60 photos, 6 breeds).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

torch, torchvision, timm and torchmetrics are in the optional `vision` extra, so plain `uv sync`
works without them (stubs import them lazily or under `TYPE_CHECKING`). Install them with
`uv sync --extra vision`; the lock does not pin a CUDA build. Tests marked `heavy` need that extra
and `live` tests need the pretrained COCO weights from the network; both are deselected by default
(`uv run pytest -m heavy`).

torchmetrics `MeanAveragePrecision` also needs a COCO backend that is not in the lock (the scaffold
was locked offline): add it with `uv add --optional vision pycocotools` (or `faster-coco-eval` and
`backend="faster_coco_eval"`) before you implement `evaluate_detector`.

Outside the scaffold (deliverables you write): a README table with the test macro F1 and the
linear-probe baseline, the cat and dog AP and mAP@0.5:0.95 on COCO val2017, and the error-analysis
report (`render_report` produces it). These are checked by reading the README, not by tests.

Done when no test is skipped, the README table above holds real numbers and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
