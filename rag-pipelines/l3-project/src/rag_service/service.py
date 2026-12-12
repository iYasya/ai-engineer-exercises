"""The RAG service: retrieve -> refuse or assemble -> generate -> verify citations."""

from __future__ import annotations

import logging
from collections.abc import Callable

from rag_service.config import Settings
from rag_service.models import Answer, Principal
from rag_service.protocols import Generator
from rag_service.retrieval import Retriever

logger = logging.getLogger(__name__)

NOT_FOUND_TEXT = "Not found in the documentation."


class RagService:
    def __init__(
        self,
        retriever: Retriever,
        generator: Generator,
        settings: Settings,
        *,
        count_tokens: Callable[[str], int],
    ) -> None:
        raise NotImplementedError

    async def answer(self, question: str, principal: Principal) -> Answer:
        """1. retrieve; no chunk above the threshold -> `Answer(status="refused", text=
        NOT_FOUND_TEXT)` without calling the generator.
        2. assemble context within the token budget.
        3. generate; verify every cited id is among the chunks in the prompt; an invented id ->
        regenerate up to `settings.max_regenerations` times, then `status="rejected"`.
        An answer with no citations at all is also invalid (decide and document).
        `Answer.context` carries the chunks that were in the prompt of the returned answer.
        4. Record a `Trace` (stage latency, tokens, cost) and log it with the request id.
        Generator/store errors propagate; do not turn them into a refusal."""
        raise NotImplementedError
