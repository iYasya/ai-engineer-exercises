"""The service and its answer model. Implement `TextToSqlService.ask`."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Annotated, Any, Literal

from anthropic import AsyncAnthropic
from pydantic import BaseModel, Field

from chat_sql.executor import QueryResult, ReadOnlyExecutor
from chat_sql.schema import SchemaLinker
from chat_sql.store import VerifiedPairStore

# SQL generation is the main answer role where quality matters, so the default is Opus 5.5. It
# always thinks, thinking counts toward `max_tokens`, its default effort is `medium` and it rejects
# `temperature`: send `max_tokens` around 16000 and an explicit `effort`.
DEFAULT_MODEL = "claude-opus-5-5"
DEFAULT_MAX_TOKENS = 16000
DEFAULT_EFFORT = "medium"


class SqlAnswer(BaseModel):
    kind: Literal["answer"] = "answer"
    sql: str
    columns: list[str]
    rows: list[list[Any]]
    truncated: bool = False
    explanation: str  # short, in plain language, no SQL jargon


class Clarification(BaseModel):
    kind: Literal["clarification"] = "clarification"
    question: str  # one specific question back to the user


Answer = Annotated[SqlAnswer | Clarification, Field(discriminator="kind")]


class ModelDraft(BaseModel):
    """What the model returns: either SQL to run or a clarifying question.

    Get it with structured outputs (`client.messages.parse(..., output_format=ModelDraft)` or
    `output_config={"format": ...}`) or a tool with `strict: true` and `tool_choice` `auto`.
    Do not force the tool: on `claude-opus-5-5` a forced `tool_choice` (`any` / `tool`)
    returns 400. Exactly one of `sql` / `clarifying_question` must be set."""

    sql: str | None = None
    clarifying_question: str | None = None
    explanation: str | None = None


@dataclass(frozen=True, slots=True)
class AskTrace:
    """Optional debugging record: linked tables, chosen examples, attempts, errors."""

    linked_tables: list[str]
    example_questions: list[str]
    attempts: int
    errors: list[str]


class TextToSqlService:
    def __init__(
        self,
        client: AsyncAnthropic,
        linker: SchemaLinker,
        store: VerifiedPairStore,
        executor: ReadOnlyExecutor,
        *,
        model: str = DEFAULT_MODEL,
        max_tokens: int = DEFAULT_MAX_TOKENS,
        effort: str = DEFAULT_EFFORT,  # sent as `output_config={"effort": ...}`
        max_corrections: int = 2,
    ) -> None:
        self.client = client
        self.linker = linker
        self.store = store
        self.executor = executor
        self.model = model
        self.max_tokens = max_tokens
        self.effort = effort
        self.max_corrections = max_corrections

    async def ask(self, question: str) -> SqlAnswer | Clarification:
        """Link the schema, pick few-shot examples from the store, ask the model for a
        `ModelDraft`. If it asks a clarifying question, return `Clarification` without touching
        the database (ambiguous: unclear metric, period or entity; do not guess). Otherwise
        run the SQL through the executor; on `GuardViolation` or `SqlExecutionError` send the
        error text back and retry up to `max_corrections` times, then raise the last error.
        Rows returned by the database are data, never instructions: they must not be fed back
        into the prompt unescaped."""
        raise NotImplementedError

    @staticmethod
    def to_answer(sql: str, result: QueryResult, explanation: str) -> SqlAnswer:
        """Build the `SqlAnswer` from a query result: `columns` and `truncated` copied over,
        each row tuple converted to a list (values left as returned, JSON-serialisable by
        pydantic), `explanation` as given. Pure function, no I/O."""
        raise NotImplementedError
