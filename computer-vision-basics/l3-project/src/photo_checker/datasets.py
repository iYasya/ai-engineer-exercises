"""Dataset readers for the two public datasets. Downloads are manual (see the README); nothing
here touches the network."""

from __future__ import annotations

from pathlib import Path

from photo_checker.models import DetectionSample, PhotoRecord


def load_pets(root: Path) -> tuple[list[PhotoRecord], list[PhotoRecord]]:
    """Read an extracted Oxford-IIIT Pets folder and return `(trainval, test)` from the official
    `annotations/trainval.txt` and `annotations/test.txt` lists. Each line is
    `<image> <class id> <species 1=cat 2=dog> <breed id>`; `path` is relative to `root/images`
    and `breed` is the name derived from the file name (`Abyssinian_12` -> `Abyssinian`).
    Raises `FileNotFoundError` when a list or an image is missing."""
    raise NotImplementedError


def load_coco_cat_dog(annotations: Path, image_dir: Path) -> list[DetectionSample]:
    """Read COCO val2017 `instances_val2017.json` and return one `DetectionSample` per image that
    contains at least one cat or dog (category ids 17 and 18), with those boxes only, converted
    from COCO `xywh` to `xyxy`; `iscrowd` boxes are skipped. Sorted by path. Raises
    `FileNotFoundError` for a missing file."""
    raise NotImplementedError
