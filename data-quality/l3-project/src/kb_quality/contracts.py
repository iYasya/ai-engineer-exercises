"""ODCS data contracts and the compatibility check used in CI."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from pydantic import BaseModel


class ContractColumn(BaseModel):
    name: str
    logical_type: str  # ODCS `logicalType`: string, integer, timestamp, ...
    required: bool = False
    unique: bool = False


class DataContract(BaseModel):
    """The parts of an ODCS contract the pipeline cares about."""

    id: str
    version: str
    owner: str
    columns: list[ContractColumn]
    freshness_hours: int  # the SLA
    quality_rules: list[dict[str, Any]] = []


@dataclass(frozen=True)
class Incompatibility:
    column: str | None
    reason: str  # e.g. "column removed", "type changed string -> integer"


def load_contract(path: Path) -> DataContract:
    """Parse an ODCS YAML file (see `contracts/documents.odcs.yaml`). `ValueError` with the file
    name for missing owner, schema or SLA."""
    raise NotImplementedError


def compare_schema(contract: DataContract, actual: dict[str, str]) -> list[Incompatibility]:
    """Compare the producer's real schema (column -> logical type) with the contract. Removed
    column, changed type and a missing required column are incompatible; a new optional column
    is not. Empty list means compatible."""
    raise NotImplementedError


def compare_versions(old: DataContract, new: DataContract) -> list[Incompatibility]:
    """Breaking changes between two versions of the same contract (for a PR that edits the YAML).
    Also require a major version bump when the list is not empty."""
    raise NotImplementedError


def check_repository(contracts_dir: Path, actual_schemas: dict[str, dict[str, str]]) -> list[str]:
    """For CI: every source in `actual_schemas` (keyed by contract id) must have a contract in
    `contracts_dir`, and its schema must be compatible. Returns human-readable problems; the CI
    step exits non-zero when the list is not empty."""
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    """CI entry point: `--contracts DIR --schemas FILE.json` (producer schemas keyed by contract
    id). Prints each problem from `check_repository` and returns 1 if any, else 0. Add an
    `if __name__ == "__main__": raise SystemExit(main())` block so `python -m` works."""
    raise NotImplementedError
