"""The eval set (30+ pages with ground truth) and the CI gate."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from doc_convert.models import Block, PageRoute
from doc_convert.pdf import PdfEngines


@dataclass(frozen=True, slots=True)
class EvalPage:
    """One page with hand-made ground truth, loaded from `eval/manifest.json`."""

    file: str
    page: int
    text: str
    tables: list[list[list[str]]]
    block_order: list[str]
    origin: str = ""  # where the page comes from: "arxiv", "internet-archive", "financial-report"
    expected_route: str | None = None


DEFAULT_THRESHOLDS_PATH = Path("eval/thresholds.toml")
DEFAULT_MANIFEST_PATH = Path("eval/manifest.json")


@dataclass(frozen=True, slots=True)
class EvalThresholds:
    """Pass bars read from the config file, not hard-coded in the CI step."""

    max_cer: float
    min_table_accuracy: float
    max_reading_order_errors: int


@dataclass(frozen=True, slots=True)
class RouteRow:
    """One row of the report table: the metrics of the pages that took one route."""

    route: PageRoute
    pages: int
    cer: float
    table_cell_accuracy: float | None  # None when no page of this route has a table
    reading_order_errors: int


@dataclass(frozen=True, slots=True)
class EvalReport:
    rows: list[RouteRow]

    def passes(self, thresholds: EvalThresholds) -> bool:
        """True only when every row meets every threshold (a missing table accuracy is skipped)."""
        raise NotImplementedError

    def to_table(self) -> str:
        """Plain-text table with the columns route, pages, CER, table cell accuracy,
        reading-order errors."""
        raise NotImplementedError


def load_thresholds(config: Path) -> EvalThresholds:
    """Read the thresholds from the TOML config file (`DEFAULT_THRESHOLDS_PATH`,
    `eval/thresholds.toml`, which you create) with the keys `max_cer`, `min_table_accuracy` and
    `max_reading_order_errors`. Raises `ValueError` when a key is missing."""
    raise NotImplementedError


def load_eval_set(manifest: Path) -> list[EvalPage]:
    """Read the manifest. Raises `ValueError` when it has fewer than 30 pages or a page lacks
    ground truth (the CI gate must not pass on a hollow eval set)."""
    raise NotImplementedError


def blocks_to_text(blocks: list[Block]) -> str:
    """Flatten parsed blocks to the plain text compared with `EvalPage.text`."""
    raise NotImplementedError


async def run_eval(pages: list[EvalPage], root: Path, engines: PdfEngines) -> EvalReport:
    """Convert every eval page, compute the three metrics and aggregate them per route (the
    route each page actually took, from `ConvertedDocument.routes`)."""
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    """CLI used by CI (`--manifest` default `eval/manifest.json`, `--thresholds` default
    `eval/thresholds.toml`): run the eval, print the table, return 0 if it passes the thresholds and
    1 otherwise (so the workflow step fails). Add an
    `if __name__ == "__main__": raise SystemExit(main())` block: without it
    `python -m doc_convert.evaluation` (the CI step) imports the module and exits 0."""
    raise NotImplementedError
