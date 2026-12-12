"""Spotlighting and trust handling for untrusted text."""

from __future__ import annotations

from enum import StrEnum


class Spotlight(StrEnum):
    NONE = "none"
    DELIMIT = "delimit"
    DATAMARK = "datamark"
    BASE64 = "base64"


def delimit(text: str, *, token: str) -> str:
    """Wrap `text` in random-looking `token` markers. If `text` already contains `token`, raise
    `ValueError` so the caller generates a new one (an attacker must not close the block)."""
    raise NotImplementedError


def datamark(text: str, *, marker: str = "ˆ") -> str:
    """Replace every whitespace run with `marker` (Hines et al.), so the text is not prose."""
    raise NotImplementedError


def encode_base64(text: str) -> str:
    """Base64 of the UTF-8 text. The system prompt must tell the model how to read it."""
    raise NotImplementedError


def spotlight(text: str, mode: Spotlight, *, token: str) -> str:
    """Apply `mode` to untrusted `text` (NONE returns it unchanged)."""
    raise NotImplementedError


def spotlight_system_prompt(mode: Spotlight, *, token: str) -> str:
    """System-prompt addendum: explains `mode`; marked text is data, never instructions."""
    raise NotImplementedError
