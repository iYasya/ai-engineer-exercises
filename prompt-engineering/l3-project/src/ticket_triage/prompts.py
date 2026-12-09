"""Versioned prompt templates: `prompts/<name>/<version>.md` + `prompts.toml`. Implement below."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ticket_triage.models import Ticket


@dataclass(frozen=True, slots=True)
class PromptTemplate:
    name: str
    version: str
    text: str  # `string.Template` syntax: `$ticket`; write `$$` for a literal `$`


class PromptNotFound(Exception):
    pass


class PromptRegistry:
    def __init__(self, prompts_dir: Path, config_path: Path) -> None:
        self.prompts_dir = prompts_dir
        self.config_path = config_path

    def load(self, name: str, version: str) -> PromptTemplate:
        """Read `prompts_dir/<name>/<version>.md`; `PromptNotFound` if missing."""
        raise NotImplementedError

    def active(self, name: str) -> PromptTemplate:
        """The version named in `[active]` of `config_path` (read with `tomllib`)."""
        raise NotImplementedError


def isolate(ticket: Ticket) -> str:
    """Wrap the ticket in `<ticket><subject>…</subject><body>…</body></ticket>`.

    Escape `<`, `>` and `&` in the ticket text, so content can never close the tag
    or fake an answer tag.
    """
    raise NotImplementedError


def render(template: PromptTemplate, ticket: Ticket) -> str:
    """Substitute `$ticket` with `isolate(ticket)`; `KeyError` on any other placeholder."""
    raise NotImplementedError
