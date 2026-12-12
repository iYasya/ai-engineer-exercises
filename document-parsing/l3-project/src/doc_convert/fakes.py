"""Deterministic engines for tests (working test infrastructure, not the exercise).

Each fake returns canned blocks per (path, page), records its calls, and can be told to
fail: a key in `failing` raises `PageEngineError` (a page failure), a key in `buggy` raises
`RuntimeError` (a bug that must propagate). The router and the service are tested with them:
no layout parsing, OCR or LLM.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from doc_convert.engines import PageEngineError
from doc_convert.models import Block, BlockType


def paragraph(text: str, page: int = 1) -> Block:
    return Block(type=BlockType.PARAGRAPH, text=text, page=page)


@dataclass
class _Canned:
    name: str
    pages: dict[tuple[str, int], list[Block]] = field(default_factory=dict)
    calls: list[tuple[str, int]] = field(default_factory=list)
    failing: set[tuple[str, int]] = field(default_factory=set)
    buggy: set[tuple[str, int]] = field(default_factory=set)

    def _answer(self, pdf_path: str, page_number: int) -> list[Block]:
        key = (pdf_path, page_number)
        self.calls.append(key)
        if key in self.failing:
            raise PageEngineError(f"{self.name} failed on {key}")
        if key in self.buggy:
            raise RuntimeError(f"{self.name} bug on {key}")
        blocks = self.pages.get(key, [paragraph(f"{self.name}:{page_number}", page_number)])
        return [b.model_copy() for b in blocks]


class FakeFastParser(_Canned):
    def __init__(self) -> None:
        super().__init__("fast")

    def parse_page(self, pdf_path: str, page_number: int) -> list[Block]:
        return self._answer(pdf_path, page_number)


class FakeOcr(_Canned):
    def __init__(self) -> None:
        super().__init__("ocr")

    def recognize_page(self, pdf_path: str, page_number: int) -> list[Block]:
        return self._answer(pdf_path, page_number)


class FakeVision(_Canned):
    def __init__(self) -> None:
        super().__init__("vision")

    async def parse_page(self, pdf_path: str, page_number: int) -> list[Block]:
        return self._answer(pdf_path, page_number)
