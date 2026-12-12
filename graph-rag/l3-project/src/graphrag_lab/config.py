"""Model ids per role. They live here (or in env), never inline in calls."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel


class LLMRole(StrEnum):
    EXTRACTION = "extraction"
    SUMMARY = "summary"
    ANSWER = "answer"
    JUDGE = "judge"


class ModelSettings(BaseModel, frozen=True):
    """Bulk roles (extraction over 200+ articles, community summaries, 240 answers) default to
    `claude-haiku-5-5` ($0.10/$0.50 per MTok); the judge, where quality matters, stays on
    `claude-opus-5-5`. With Opus everywhere the run costs ~$20+ instead of ~$2-5."""

    extraction: str = "claude-haiku-5-5"
    summary: str = "claude-haiku-5-5"
    answer: str = "claude-haiku-5-5"
    judge: str = "claude-opus-5-5"

    def for_role(self, role: LLMRole) -> str:
        """The model id for `role`."""
        raise NotImplementedError

    @classmethod
    def from_env(cls) -> ModelSettings:
        """Override per role with `GRAPHRAG_MODEL_EXTRACTION`, `..._SUMMARY`, `..._ANSWER` and
        `..._JUDGE`; unset variables keep the defaults."""
        raise NotImplementedError
