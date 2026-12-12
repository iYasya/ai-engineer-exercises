"""The gateway: detect -> pseudonymise -> provider -> restore, with PII-free logging."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from typing import Protocol

from pii_gateway.config import PROVIDER_MODEL
from pii_gateway.detection import PiiDetector
from pii_gateway.models import Ticket
from pii_gateway.provider import LlmProvider
from pii_gateway.stores import ConversationStore


class Tracer(Protocol):
    """Where the gateway writes trace spans (`leakscan.RecordingTracer` in tests, an OpenTelemetry
    adapter in production)."""

    def record(self, name: str, **attributes: object) -> None: ...


@dataclass(frozen=True, slots=True)
class Pricing:
    """USD per million tokens. No defaults: fill in the provider's current prices."""

    input_per_mtok: float
    output_per_mtok: float


@dataclass(frozen=True, slots=True)
class GatewayResult:
    ticket_id: str
    answer: str  # placeholders restored, for the caller only


class PiiGateway:
    def __init__(
        self,
        detector: PiiDetector,
        provider: LlmProvider,
        conversations: ConversationStore,
        tracer: Tracer,
        *,
        pricing: Pricing,
        prompt_version: str,
        clock: Callable[[], datetime],
        model: str = PROVIDER_MODEL,
    ) -> None:
        self._detector = detector
        self._provider = provider
        self._conversations = conversations
        self._tracer = tracer
        self._pricing = pricing
        self._prompt_version = prompt_version
        self._clock = clock  # returns an aware UTC datetime
        self._model = model

    async def process(self, ticket: Ticket) -> GatewayResult:
        """Summarise one ticket through the provider.

        Order is fixed: detect, pseudonymise, provider call, restore, then store the
        conversation row (`created_at=clock()`, tokens and cost from the provider usage and
        `pricing`, `prompt_version`; `content` is the pseudonymised prompt and answer, never the
        restored text). The provider only ever sees the pseudonymised text. Logs (stdlib
        `logging`) and `tracer` spans written along the way carry ids, counts and placeholder
        types, never PII values (the PII scan test checks this). If detection fails, the provider
        is NOT called (fail closed) and the error propagates.
        """
        raise NotImplementedError
