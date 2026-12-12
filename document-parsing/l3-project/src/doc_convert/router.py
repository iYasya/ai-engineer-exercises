"""Page routing: text layer -> fast parser, scan -> OCR, hard page -> vision LLM."""

from __future__ import annotations

from dataclasses import dataclass

from doc_convert.models import RouteDecision


@dataclass(frozen=True, slots=True)
class PageProfile:
    """Cheap signals about one PDF page, computed without parsing its layout."""

    page: int  # 1-based
    char_count: int  # characters in the text layer
    image_coverage: float  # share of the page area covered by images, 0.0-1.0
    table_count: int  # tables detected by a cheap check
    column_count: int  # text columns detected from block x-positions; 1 = single column
    has_forms_or_annotations: bool


@dataclass(frozen=True, slots=True)
class RoutingConfig:
    min_chars_for_text_layer: int = 50
    scan_image_coverage: float = 0.8
    hard_table_count: int = 3  # your own thresholds; tune them on the eval set
    hard_column_count: int = 2


def profile_page(pdf_path: str, page_number: int) -> PageProfile:
    """Measure one page (PyMuPDF: text length, image rectangles, tables, columns, widgets).

    Raises `IndexError` for a page outside the document.
    """
    raise NotImplementedError


def choose_route(profile: PageProfile, config: RoutingConfig, source: str) -> RouteDecision:
    """Pure function from signals to a route plus a human-readable `reason`.

    A page with little or no text and a large image is `OCR`; a page that has a text layer but is
    hard (tables, several columns or forms, see `RoutingConfig`) is `VISION`;
    everything else is `FAST`. A page with a text layer *and* a full-page
    image (a scan with a hidden OCR layer) must be decided deliberately and covered by a test.
    `reason` names the signal and its value that decided the route.
    """
    raise NotImplementedError


def log_route(decision: RouteDecision) -> None:
    """Log the decision (source, page, route, reason) with `logging`, one record per page."""
    raise NotImplementedError
