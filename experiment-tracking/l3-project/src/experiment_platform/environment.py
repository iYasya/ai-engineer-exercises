"""Reproducibility metadata: git state, data version and the Python environment."""

from __future__ import annotations

from pathlib import Path

from experiment_platform.models import GitState


def git_state(repo: Path) -> GitState:
    """Current HEAD commit sha and whether the working tree has uncommitted changes.

    Raises `RuntimeError` if `repo` is not a git repository. Must not require network.
    """
    raise NotImplementedError


def data_version(dvc_file: Path) -> str:
    """The content hash recorded in a DVC pointer file (the `md5` of its first `outs` entry).

    Reads the YAML only; it does not need the `dvc` CLI. Raises `FileNotFoundError` if the pointer
    file is missing and `ValueError` if it has no `outs` hash.
    """
    raise NotImplementedError


def file_sha256(path: Path) -> str:
    """Hex sha256 of a file's bytes, for datasets that are not DVC-tracked."""
    raise NotImplementedError


def collect_environment() -> dict[str, str]:
    """Python version, platform and the pinned versions of the packages that affect results
    (at least scikit-learn, numpy, mlflow, optuna). JSON-serialisable; stable between calls."""
    raise NotImplementedError
