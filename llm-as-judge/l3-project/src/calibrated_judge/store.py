"""Persistence of grades, so every score can be traced to a judge prompt version and model."""

from __future__ import annotations

from pathlib import Path

from calibrated_judge.models import Grade


def append_grades(path: Path, grades: list[Grade]) -> None:
    """Append one JSON line per grade (`Grade.model_dump_json`). Creates the file if needed."""
    raise NotImplementedError


def read_grades(path: Path) -> list[Grade]:
    """Read them back. Raises `ValueError` naming the line on a corrupt row."""
    raise NotImplementedError
