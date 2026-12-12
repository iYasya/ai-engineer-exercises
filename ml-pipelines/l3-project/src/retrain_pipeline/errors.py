from __future__ import annotations


class PipelineError(Exception):
    """Base class for pipeline failures."""


class TransientError(PipelineError):
    """A retryable failure (network, 5xx). Only the ingest step retries on it."""


class ValidationFailed(PipelineError):
    """Raised by `validate` when data breaks a rule; carries the list of violations."""

    def __init__(self, violations: list[str]) -> None:
        super().__init__("; ".join(violations))
        self.violations = violations
