"""Masking of personal data in prompt text."""

from __future__ import annotations


def redact(text: str) -> str:
    """Replace e-mail addresses with `[EMAIL]` and phone numbers (international and local forms,
    spaces/dashes/parentheses allowed) with `[PHONE]`. Plain digits such as `2026`, token counts
    or order ids shorter than a phone number must stay. Idempotent:
    `redact(redact(x)) == redact(x)`.

    This mirrors what the Collector does in production (the Collector config is the line of
    defence you ship; this function is the reference the Collector patterns are tested against).
    """
    raise NotImplementedError
