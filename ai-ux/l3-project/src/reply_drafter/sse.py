"""Server-Sent Events wire format for `StreamEvent`."""

from __future__ import annotations

from pydantic import BaseModel


def encode_sse(event: BaseModel) -> str:
    """Encode one stream event as an SSE frame: `event: <type>\\ndata: <json>\\n\\n`, where the
    JSON is the event's model dump. Newlines inside text must not break the frame."""
    raise NotImplementedError
