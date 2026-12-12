"""Hub access behind a Protocol: a working in-memory fake for tests, the real one for `live`."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Protocol


class HubClient(Protocol):
    """The Hub operations this project uses. Revisions are commit hashes."""

    def push_dataset(self, repo_id: str, folder: Path, *, private: bool = True) -> str:
        """Upload `folder` as a dataset repo and return the new commit hash."""
        ...

    def push_model(
        self, repo_id: str, folder: Path, model_card: str, *, private: bool = True
    ) -> str:
        """Upload model + tokenizer files from `folder` plus the model card (README.md); return
        the commit hash."""
        ...

    def download_model(self, repo_id: str, revision: str) -> Path:
        """Return a local folder with the files at exactly `revision`. A branch name such as
        `main` is not a pin: raise `ValueError`. Unknown revision -> `KeyError`."""
        ...


class HfHubClient:
    """The real `HubClient` over `huggingface_hub.HfApi` (import it lazily; `ml` extra).

    Pushes use `create_repo(..., private=private, exist_ok=True)` and `upload_folder`, returning
    the commit hash (`CommitInfo.oid`); `push_dataset` passes `repo_type="dataset"` to both (the
    default repo type is a model repo). `download_model` uses `snapshot_download(repo_id,
    revision=...)`. The token comes from `HF_TOKEN` / the cached login. Used by `live` tests.
    """

    def __init__(self, token: str | None = None) -> None:
        self._token = token

    def push_dataset(self, repo_id: str, folder: Path, *, private: bool = True) -> str:
        raise NotImplementedError

    def push_model(
        self, repo_id: str, folder: Path, model_card: str, *, private: bool = True
    ) -> str:
        raise NotImplementedError

    def download_model(self, repo_id: str, revision: str) -> Path:
        raise NotImplementedError


class FakeHub:
    """In-memory Hub: each push snapshots the folder's files under a sha1-based commit hash.

    Test infrastructure, already working. `download_model` materializes the snapshot into a
    temporary folder it owns.
    """

    def __init__(self, workdir: Path) -> None:
        self._workdir = workdir
        self._commits: dict[tuple[str, str], dict[str, bytes]] = {}
        self.pushes: list[tuple[str, str, bool]] = []  # (repo_id, commit hash, private), in order

    def _commit(self, repo_id: str, files: dict[str, bytes], private: bool) -> str:
        digest = hashlib.sha1(repo_id.encode())
        for name in sorted(files):
            digest.update(name.encode())
            digest.update(files[name])
        sha = digest.hexdigest()
        self._commits[(repo_id, sha)] = files
        self.pushes.append((repo_id, sha, private))
        return sha

    @staticmethod
    def _read(folder: Path) -> dict[str, bytes]:
        return {
            p.relative_to(folder).as_posix(): p.read_bytes()
            for p in sorted(folder.rglob("*"))
            if p.is_file()
        }

    def push_dataset(self, repo_id: str, folder: Path, *, private: bool = True) -> str:
        return self._commit(repo_id, self._read(folder), private)

    def push_model(
        self, repo_id: str, folder: Path, model_card: str, *, private: bool = True
    ) -> str:
        files = self._read(folder)
        files["README.md"] = model_card.encode()
        return self._commit(repo_id, files, private)

    def download_model(self, repo_id: str, revision: str) -> Path:
        if len(revision) != 40:
            raise ValueError(f"revision must be a 40-char commit hash, got {revision!r}")
        files = self._commits[(repo_id, revision)]
        target = self._workdir / f"{repo_id.replace('/', '__')}@{revision}"
        for name, data in files.items():
            path = target / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        return target
