"""Per-turn latency: end of user speech -> first agent audio, with a per-stage budget."""

from __future__ import annotations

from dataclasses import dataclass

from booking_voice.models import Turn


@dataclass(frozen=True)
class LatencyBudget:
    """Milliseconds allowed per stage; the learner fills real numbers (no defaults on purpose)."""

    stt_ms: int
    llm_first_token_ms: int
    tts_first_audio_ms: int
    network_ms: int

    def total_ms(self) -> int:
        raise NotImplementedError


class LatencyLog:
    def start_turn(self) -> Turn:
        """Create and store a new Turn with consecutive ids starting at 1."""
        raise NotImplementedError

    def mark(self, turn_id: int, stage: str, at: float) -> None:
        """Record a stage timestamp. Raises KeyError for an unknown turn."""
        raise NotImplementedError

    def turn_latency_ms(self, turn_id: int) -> float | None:
        """`agent_first_audio - user_speech_end` in ms, or None while either is missing."""
        raise NotImplementedError

    def stage_durations_ms(self, turn_id: int) -> dict[str, float]:
        """Per-stage durations between consecutive recorded timestamps."""
        raise NotImplementedError

    def percentile(self, q: float) -> float:
        """Nearest-rank percentile (0 < q <= 100) over completed turns. ValueError if none."""
        raise NotImplementedError

    def over_budget(self, budget: LatencyBudget) -> list[tuple[int, str]]:
        """(turn_id, stage) pairs whose stage duration exceeded the budget."""
        raise NotImplementedError


def render_dashboard(log: LatencyLog) -> str:
    """Self-contained HTML (or text) showing p50/p95 and the per-stage breakdown. No network."""
    raise NotImplementedError
