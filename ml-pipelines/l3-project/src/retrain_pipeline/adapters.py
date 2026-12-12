"""Real adapters behind the ports in `protocols.py`. Tests use the fakes in `tests/conftest.py`;
these are what the CLI, the Prefect flow and the Docker scoring job build."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date
from pathlib import Path

from retrain_pipeline.models import DateRange, Model, Prediction, RawRow


class CsvDataSource:
    """`DataSource` over a CSV export. `ingested_at` is parsed to a `date`."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def fetch(self, window: DateRange) -> list[RawRow]:
        """Rows with `window.start <= ingested_at < window.end`, in file order. A missing file
        raises `FileNotFoundError` (not retried)."""
        raise NotImplementedError


class PostgresDataSource:
    """`DataSource` over the PostgreSQL table of adult rows from the ingestion task, filtered by
    `ingested_at`. psycopg imported lazily (the `db` extra), never connects in `__init__`.
    Marker `integration`."""

    def __init__(self, dsn: str, table: str = "adult") -> None:
        self.dsn = dsn
        self.table = table

    def fetch(self, window: DateRange) -> list[RawRow]:
        """Rows with `window.start <= ingested_at < window.end`; connection errors are
        `TransientError`, a missing table is not."""
        raise NotImplementedError


class FileStepStore:
    """`StepStore` as one JSON index under `work_dir`; each output is a file inside `work_dir`
    and its reference is that file's path relative to `work_dir`. Only load files you wrote
    yourself (pickle/joblib run code on load)."""

    def __init__(self, work_dir: Path) -> None:
        self.work_dir = work_dir

    def get(self, step: str, input_hash: str) -> str | None:
        raise NotImplementedError

    def put(self, step: str, input_hash: str, output: object) -> str:
        """Write the output file and then the index, each atomically (temp file + rename), so a
        crash never leaves a half-written entry."""
        raise NotImplementedError

    def load(self, output_ref: str) -> object:
        """`KeyError` for a reference that is not in the index."""
        raise NotImplementedError


class FileModelRegistry:
    """`ModelRegistry` on disk: one file per version plus an aliases file under `root`.
    Only load files you wrote yourself (pickle/joblib run code on load)."""

    def __init__(self, root: Path) -> None:
        self.root = root

    def register(self, model: Model, version: str, metrics: dict[str, float]) -> str:
        raise NotImplementedError

    def get_by_alias(self, alias: str) -> tuple[str, Model] | None:
        raise NotImplementedError

    def set_alias(self, alias: str, version: str) -> None:
        """Raises `KeyError` for an unregistered version."""
        raise NotImplementedError


class PostgresPredictionStore:
    """`PredictionStore` over PostgreSQL (`sql/predictions.sql`), psycopg imported lazily (the
    `db` extra). Never connects in `__init__`. Marker `integration`."""

    def __init__(self, dsn: str) -> None:
        self.dsn = dsn

    def read_entities(self, score_date: date) -> list[RawRow]:
        raise NotImplementedError

    def upsert(self, predictions: Sequence[Prediction]) -> int:
        """`INSERT ... ON CONFLICT (entity_id, score_date) DO UPDATE` in one transaction."""
        raise NotImplementedError
