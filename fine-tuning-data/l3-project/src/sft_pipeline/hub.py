"""Dataset versioning, the dataset card and publishing to a private Hub repository."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from sft_pipeline.report import FilterReport
from sft_pipeline.split import Splits


@dataclass(frozen=True)
class DatasetVersion:
    """`version` is a content hash of the serialised splits (same input, same version)."""

    version: str
    train_path: Path
    val_path: Path
    test_path: Path


class HubClient(Protocol):
    """What publishing needs from the Hub. A dataset version is one commit on `main` plus a tag
    named after `DatasetVersion.version` (a Hub `revision` is a branch, tag or commit hash, so the
    tag is what consumers pin). The real one is `HfDatasetHub`; tests use `FakeHub`."""

    def create_private_dataset_repo(self, repo_id: str) -> None:
        """Create a private dataset repo; a no-op when it already exists."""
        ...

    def upload_folder(self, repo_id: str, folder: Path, commit_message: str) -> str:
        """Upload every file of `folder` to `main` in one commit and return its commit hash.
        Uploading unchanged content returns the current head instead of an empty commit."""
        ...

    def create_tag(self, repo_id: str, tag: str, revision: str) -> None:
        """Tag commit `revision`. Re-tagging the same commit is a no-op; a tag that already
        points at another commit raises `ValueError`."""
        ...


class HfDatasetHub:
    """The real `HubClient` over `huggingface_hub.HfApi` (`hf` extra, import it lazily):
    `create_repo(repo_type="dataset", private=True, exist_ok=True)`, `upload_folder(...)`
    returning `CommitInfo.oid`, `create_tag(repo_id, tag=..., revision=..., repo_type="dataset")`.
    `create_tag(exist_ok=True)` silently keeps a tag that points at another commit, so to honour
    the Protocol look the tag up first (`list_repo_refs(repo_id, repo_type="dataset").tags`,
    `GitRefInfo.target_commit`): same commit -> no-op, other commit -> `ValueError`.
    The token comes from `HF_TOKEN` or the cached login. Used by the `live` test and `main`."""

    def __init__(self, token: str | None = None) -> None:
        self._token = token

    def create_private_dataset_repo(self, repo_id: str) -> None:
        raise NotImplementedError

    def upload_folder(self, repo_id: str, folder: Path, commit_message: str) -> str:
        raise NotImplementedError

    def create_tag(self, repo_id: str, tag: str, revision: str) -> None:
        raise NotImplementedError


def write_dataset(splits: Splits, out_dir: Path) -> DatasetVersion:
    """Write `train.jsonl`, `val.jsonl`, `test.jsonl` (one `{"messages": [...]}` per line; no
    customer ids) into `out_dir` and return the version. Deterministic bytes: same splits give
    the same version string. Creates `out_dir` if needed."""
    raise NotImplementedError


def render_dataset_card(version: DatasetVersion, splits: Splits, report: FilterReport) -> str:
    """Markdown README for the Hub: YAML front matter, source description, split sizes, the
    filter report table and the version."""
    raise NotImplementedError


def publish(client: HubClient, repo_id: str, version: DatasetVersion, card: str) -> str:
    """Create the private repo (idempotent), write `card` as `README.md` next to the three JSONL
    files, upload that folder in one commit and tag the commit with `version.version`.
    Returns the commit hash. Publishing the same version twice is a no-op (same commit, same
    tag). Never makes the repository public."""
    raise NotImplementedError


class FakeHub:
    """Working in-memory `HubClient` (test infrastructure). Commit hashes are sha1 over the
    sorted files, so identical content gives the same commit (no empty commits)."""

    def __init__(self) -> None:
        self.repos: dict[str, bool] = {}  # repo_id -> private
        self.commits: dict[tuple[str, str], dict[str, bytes]] = {}  # (repo, sha) -> files
        self.heads: dict[str, str] = {}  # repo -> sha of main
        self.tags: dict[tuple[str, str], str] = {}  # (repo, tag) -> sha

    def create_private_dataset_repo(self, repo_id: str) -> None:
        self.repos.setdefault(repo_id, True)

    def upload_folder(self, repo_id: str, folder: Path, commit_message: str) -> str:
        if repo_id not in self.repos:
            raise KeyError(f"repo {repo_id!r} does not exist")
        files = {
            p.relative_to(folder).as_posix(): p.read_bytes()
            for p in sorted(folder.rglob("*"))
            if p.is_file()
        }
        digest = hashlib.sha1(repo_id.encode())
        for name in sorted(files):
            digest.update(name.encode() + b"\0" + files[name])
        sha = digest.hexdigest()
        self.commits[(repo_id, sha)] = files
        self.heads[repo_id] = sha
        return sha

    def create_tag(self, repo_id: str, tag: str, revision: str) -> None:
        if (repo_id, revision) not in self.commits:
            raise KeyError(f"unknown revision {revision!r} in {repo_id!r}")
        current = self.tags.get((repo_id, tag))
        if current is not None and current != revision:
            raise ValueError(f"tag {tag!r} already points at {current}")
        self.tags[(repo_id, tag)] = revision

    def files_at(self, repo_id: str, revision: str) -> dict[str, bytes]:
        """Files of a commit hash or tag (test helper)."""
        sha = self.tags.get((repo_id, revision), revision)
        return self.commits[(repo_id, sha)]
