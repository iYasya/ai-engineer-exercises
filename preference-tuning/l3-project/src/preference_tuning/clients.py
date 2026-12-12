"""External services behind Protocols. Tests use the fakes in `preference_tuning.testing`."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal, Protocol

from preference_tuning.models import Message, Verdict
from preference_tuning.settings import JUDGE_MODEL

if TYPE_CHECKING:
    import anthropic

Effort = Literal["low", "medium", "high", "xhigh", "max"]


class ReplyGenerator(Protocol):
    """The SFT model as a sampler (`Qwen/Qwen2.5-0.5B-Instruct` + the peft-lora LoRA adapter)."""

    model_id: str

    def generate(self, prompt: list[Message], n: int, *, seed: int) -> list[str]:
        """Return `n` sampled replies for one prompt (temperature > 0). Deterministic per seed."""
        ...


class ReplyScorer(Protocol):
    """A rule-based scorer or a judge turned into a number."""

    description: str

    def score(self, prompt: list[Message], reply: str) -> float:
        """Higher is better. Must be deterministic for the same input."""
        ...


class PairJudge(Protocol):
    def compare(self, prompt: list[Message], first: str, second: str) -> Verdict:
        """Which of two replies is better: "a" (first), "b" (second) or "tie".
        The caller handles position swapping; the judge sees one order per call."""
        ...


class Tracker(Protocol):
    """Experiment tracker (trackio or W&B). The project must work with any implementation."""

    def start_run(self, name: str, params: dict[str, str | int | float]) -> str:
        """Open a run and return its id."""
        ...

    def log_metrics(self, run_id: str, metrics: dict[str, float], step: int) -> None: ...

    def log_artifact(self, run_id: str, path: str) -> None: ...

    def end_run(self, run_id: str) -> None: ...


class AnthropicPairJudge:
    """Real judge over `client.messages.parse(..., output_format=<pydantic model with a
    `verdict` field>)`, reading `response.parsed_output`. Used by `live` tests and the CLI;
    when `client` is None the SDK client is built lazily on the first call, so importing the
    package needs no API key.

    The model id comes from `settings.JUDGE_MODEL`, `claude-haiku-5-5`: the judge is a bulk role
    (about 1,200 scoring calls plus about 200 win-rate calls), roughly $1 in total; switching to
    `claude-opus-5-5` costs roughly $10. Both think by default and thinking counts toward
    `max_tokens` (keep ~16000); set depth with `output_config={"effort": ...}`. Do not send
    `temperature` or `top_p` (rejected). A `refusal` stop reason or an unparsed output raises
    `RuntimeError` instead of silently becoming a tie."""

    def __init__(
        self,
        model: str = JUDGE_MODEL,
        *,
        client: anthropic.Anthropic | None = None,
        max_tokens: int = 16000,
        effort: Effort = "low",
    ) -> None:
        self.model = model
        self.max_tokens = max_tokens
        self.effort = effort
        self._client = client

    def compare(self, prompt: list[Message], first: str, second: str) -> Verdict:
        raise NotImplementedError


class HfReplyGenerator:
    """Real `ReplyGenerator` over a local model (transformers, lazy imports, `train` extra):
    the SFT model, or the SFT model plus the DPO adapter when `adapter_dir` is set (so the same
    class produces both sides of the win-rate comparison).

    `generate` applies the chat template with `add_generation_prompt=True`, samples `n` replies
    with `do_sample=True`, the given `temperature`/`top_p` and `max_new_tokens`, seeding torch
    with `seed` first, and decodes only the new tokens. Needs a GPU: tests are marked `gpu`."""

    def __init__(
        self,
        model_id: str,
        *,
        adapter_dir: str | None = None,
        temperature: float = 0.8,
        top_p: float = 0.95,
        max_new_tokens: int = 512,
    ) -> None:
        raise NotImplementedError

    def generate(self, prompt: list[Message], n: int, *, seed: int) -> list[str]:
        raise NotImplementedError
