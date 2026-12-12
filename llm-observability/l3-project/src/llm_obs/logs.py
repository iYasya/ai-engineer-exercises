"""Structured JSON logs that carry the active trace and span ids."""

from __future__ import annotations

import logging


class JsonTraceFormatter(logging.Formatter):
    """Format a record as one JSON object per line.

    Keys: `timestamp` (ISO 8601 UTC), `level`, `logger`, `message`, plus `trace_id` (32 hex) and
    `span_id` (16 hex) of the *current* span, the same form the backend shows. Outside a span the
    two keys are omitted rather than set to zeros. Extra fields passed via `extra=` are included
    when they are JSON-serialisable. Exceptions go into an `exception` key.
    """

    def format(self, record: logging.LogRecord) -> str:
        raise NotImplementedError
