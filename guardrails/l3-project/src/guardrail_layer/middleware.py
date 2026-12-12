"""The middleware. Implement `run_rail` and `GuardrailMiddleware.handle`."""

from __future__ import annotations

from collections.abc import Awaitable, Callable, Mapping

from guardrail_layer.config import LayerConfig, RailConfig
from guardrail_layer.decision_log import DecisionLog
from guardrail_layer.models import Decision, GuardedResponse
from guardrail_layer.rails import Rail

Generate = Callable[[str], Awaitable[str]]
"""The wrapped LLM call: prompt in, completion out. Cancellable."""


async def run_rail(route: str, rail: Rail, cfg: RailConfig, text: str) -> Decision:
    """Score `text` with `rail` under `cfg.timeout_s`.

    score >= `cfg.threshold` -> BLOCK, else ALLOW. On `TimeoutError` or any classifier exception
    apply `cfg.fail_mode` (OPEN -> ALLOW, CLOSED -> BLOCK) and set `timed_out` / `errored`;
    `score` is None then. `latency_ms` is measured with a monotonic clock. Never raises for
    classifier failures; `asyncio.CancelledError` must propagate.
    """
    raise NotImplementedError


class GuardrailMiddleware:
    def __init__(
        self,
        config: LayerConfig,
        rails: Mapping[str, Rail],
        generate: Generate,
        log: DecisionLog,
    ) -> None:
        """Raise `ValueError` if the config names a rail missing from `rails`."""
        self.config = config
        self.rails = rails
        self.generate = generate
        self.log = log

    async def handle(self, route: str, prompt: str) -> GuardedResponse:
        """Run the route's input rails in parallel with `generate(prompt)`. If any input rail
        blocks, cancel the generation (await the cancellation) and return a blocked response
        without running output rails. Otherwise run the output rails on the completion (also in
        parallel) and block or return it. Every `Decision` is passed to `log.record`.
        Unknown `route` -> `KeyError`."""
        raise NotImplementedError
