"""Data shapes shared by the pipeline stages."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Role = Literal["system", "user", "assistant"]
Verdict = Literal["a", "b", "tie"]


class Message(BaseModel):
    role: Role
    content: str


class ScoredReply(BaseModel):
    """One sampled SFT reply with its rule or judge score (higher is better)."""

    text: str
    score: float


class PromptSamples(BaseModel):
    """All on-policy replies for one prompt (the project uses 4 per prompt)."""

    prompt_id: str
    prompt: list[Message]  # conversational prompt, ends with a user message
    replies: list[ScoredReply]


class PreferencePair(BaseModel):
    """One DPO record in the TRL conversational format: `prompt`, `chosen`, `rejected`.

    `chosen` and `rejected` are lists holding a single assistant message each.
    """

    prompt_id: str
    prompt: list[Message]
    chosen: list[Message]
    rejected: list[Message]
    chosen_score: float
    rejected_score: float


class DatasetVersion(BaseModel):
    """Manifest of a stored pair dataset: what it was built from and how to find it again."""

    version: str  # content hash of the pairs, stable across runs
    path: str
    num_pairs: int
    num_dropped_ties: int
    sft_model: str  # id or path of the model that produced the replies
    created_by: str  # free text: scorer / judge description
    params: dict[str, str | int | float] = Field(default_factory=dict)


class Comparison(BaseModel):
    """Position-swapped judgement of the DPO reply against the SFT reply for one prompt."""

    prompt_id: str
    verdict_dpo_first: Verdict  # "a" means the DPO reply (it was shown first)
    verdict_sft_first: Verdict  # "a" means the SFT reply (it was shown first)
    dpo_tokens: int  # reply length in tokens (see `evaluate.compare_position_swapped`)
    sft_tokens: int


class ConfidenceInterval(BaseModel):
    low: float
    high: float
    level: float  # for example 0.95


class WinRateReport(BaseModel):
    """What the final report shows. Ties count as half a win (see `outcome`)."""

    win_rate: float
    ci: ConfidenceInterval
    mean_len_sft: float  # tokens
    mean_len_dpo: float  # tokens
    similar_length_win_rate: float | None  # None when no pair is within the length tolerance
    num_prompts: int
    num_inconsistent: int  # position-swapped verdicts that disagreed (counted as ties)


class RegressionResult(BaseModel):
    refusal_rate_before: float
    refusal_rate_after: float
    format_valid_before: float
    format_valid_after: float
    passed: bool
    reasons: list[str] = Field(default_factory=list)
