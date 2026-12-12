"""Test infrastructure, already working: a throwaway SQLite-backed MLflow (no server, no network),
a seeded dataset with a DVC-style pointer file, a temporary git repo and an in-memory
`DataResolver`. Tests that need the real PostgreSQL server use the `integration` marker."""

from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path

import mlflow
import pytest
import yaml
from mlflow import MlflowClient

from experiment_platform.data import Dataset, make_dataset, write_dataset
from experiment_platform.models import DataRef


class InMemoryDataResolver:
    """`DataResolver` backed by a dict: data version -> dataset file."""

    def __init__(self) -> None:
        self.files: dict[str, Path] = {}

    def checkout(self, data_version: str) -> Path:
        try:
            return self.files[data_version]
        except KeyError:
            raise LookupError(data_version) from None


@pytest.fixture
def client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> MlflowClient:
    """MlflowClient on a fresh SQLite database; the registry lives in the same database.

    With a SQLite backend, new experiments store artifacts in `./mlruns` relative to the working
    directory, so the test runs inside `tmp_path` to keep artifacts out of the project folder."""
    monkeypatch.chdir(tmp_path)
    uri = f"sqlite:///{tmp_path / 'mlflow.db'}"
    mlflow.set_tracking_uri(uri)
    mlflow.set_registry_uri(uri)
    return MlflowClient(tracking_uri=uri, registry_uri=uri)


@pytest.fixture
def dataset() -> Dataset:
    return make_dataset(seed=0)


@pytest.fixture
def data_ref(tmp_path: Path, dataset: Dataset) -> DataRef:
    """A CSV plus a `.dvc` pointer file whose md5 is the real md5 of the CSV."""
    path = tmp_path / "data" / "train.csv"
    write_dataset(dataset, path)
    md5 = hashlib.md5(path.read_bytes(), usedforsecurity=False).hexdigest()
    dvc_file = path.with_name("train.csv.dvc")
    dvc_file.write_text(yaml.safe_dump({"outs": [{"md5": md5, "path": "train.csv"}]}))
    return DataRef(path=path, dvc_file=dvc_file)


@pytest.fixture
def resolver(data_ref: DataRef) -> InMemoryDataResolver:
    resolver = InMemoryDataResolver()
    assert data_ref.dvc_file is not None
    md5 = yaml.safe_load(data_ref.dvc_file.read_text())["outs"][0]["md5"]
    resolver.files[md5] = data_ref.path
    return resolver


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A temporary git repository with one commit."""
    root = tmp_path / "repo"
    root.mkdir()
    (root / "README.md").write_text("x")
    identity = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
    for cmd in (["init", "-q"], ["add", "."], [*identity, "commit", "-qm", "init"]):
        subprocess.run(["git", *cmd], cwd=root, check=True)
    return root
