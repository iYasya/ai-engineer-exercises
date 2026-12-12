"""The eval set (30+ pages with ground truth) and the CI gate."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from doc_convert.models import Block
from doc_convert.pdf import PdfEngines


@dataclass(frozen=True, slots=True)
class EvalPage:
    """One page with hand-made ground truth, loaded from `eval/manifest.json`."""

    file: str
    page: int
    text: str
    tables: list[list[list[str]]]
    block_order: list[str]
    expected_route: str | None = None


@dataclass(frozen=True, slots=True)
class EvalThresholds:
    max_cer: float
    min_table_accuracy: float
    max_reading_order_errors: int


@dataclass(frozen=True, slots=True)
class EvalReport:
    pages: int
    mean_cer: float
    mean_table_accuracy: float
    reading_order_errors: int

    def passes(self, thresholds: EvalThresholds) -> bool:
        raise NotImplementedError


def load_eval_set(manifest: Path) -> list[EvalPage]:
    """Read the manifest. Raises `ValueError` when it has fewer than 30 pages or a page lacks
    ground truth (the CI gate must not pass on a hollow eval set)."""
    raise NotImplementedError


def blocks_to_text(blocks: list[Block]) -> str:
    """Flatten parsed blocks to the plain text compared with `EvalPage.text`."""
    raise NotImplementedError


async def run_eval(pages: list[EvalPage], root: Path, engines: PdfEngines) -> EvalReport:
    """Convert every eval page, compute the three metrics and aggregate them."""
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    """CLI used by CI: run the eval, print the report, return 0 if it passes the thresholds and
    1 otherwise (so the workflow step fails). Add an
    `if __name__ == "__main__": raise SystemExit(main())` block: without it
    `python -m doc_convert.evaluation` (the CI step) imports the module and exits 0."""
    raise NotImplementedError
