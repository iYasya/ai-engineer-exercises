"""Extraction through Structured Outputs. Implement `Extractor`."""

from __future__ import annotations

from collections.abc import AsyncIterator
from dataclasses import dataclass
from decimal import Decimal

from anthropic import AsyncAnthropic

from document_extractor.config import EFFORT, MAX_TOKENS, MODEL
from document_extractor.schema import DocumentData


class InvalidDocument(Exception):
    """The input cannot be extracted (empty, too long, not a document). Maps to HTTP 422."""


class ExtractionFailed(Exception):
    """The model call failed or its output broke the schema after repair. Maps to HTTP 502."""


@dataclass(frozen=True, slots=True)
class ExtractionResult:
    data: DocumentData
    model: str
    input_tokens: int
    output_tokens: int
    cost_usd: Decimal
    repairs: int  # repair attempts used (0 when the first answer was valid)


class Extractor:
    def __init__(
        self,
        client: AsyncAnthropic,
        model: str = MODEL,
        *,
        max_chars: int = 50_000,
        max_repairs: int = 2,
        max_tokens: int = MAX_TOKENS,
        effort: str = EFFORT,
    ) -> None:
        self.client = client
        self.model = model
        self.max_chars = max_chars
        self.max_repairs = max_repairs
        self.max_tokens = max_tokens
        self.effort = effort

    async def extract(self, text: str) -> ExtractionResult:
        """`client.messages.parse(..., max_tokens=self.max_tokens,
        output_config={"effort": self.effort}, output_format=DocumentDraft)`, no `temperature`;
        read `parsed_output`, then
        `DocumentData.model_validate(draft.model_dump())` for the business rules.

        - `InvalidDocument` for empty or over-long text, before any model call;
        - a business-rule `ValidationError` is sent back to the model with its previous answer
          for repair, at most `max_repairs` times, then `ExtractionFailed`;
        - usage and cost add up over all attempts;
        - a `ValidationError` raised by `parse` itself (the answer breaks `DocumentDraft`)
          becomes `ExtractionFailed`; that attempt's usage is not available.
        """
        raise NotImplementedError

    def stream(self, text: str) -> AsyncIterator[str | ExtractionResult]:
        """Yield partial JSON text (`str`) as the model generates it (`client.messages.stream`
        with `output_format=DocumentDraft`), then one final `ExtractionResult`.

        Validation and the business rules run only on the completed text. The result is
        yielded, not kept on `self`: one `Extractor` serves concurrent requests.
        """
        raise NotImplementedError
