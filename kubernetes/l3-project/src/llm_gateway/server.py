"""Process entrypoint: signal handling and the shutdown sequence."""

from __future__ import annotations

from llm_gateway.lifecycle import StreamTracker
from llm_gateway.settings import Settings


async def shutdown_sequence(tracker: StreamTracker, settings: Settings) -> bool:
    """Run on SIGTERM: `begin_drain()` (readiness fails, new streams get 503), then wait up to
    `settings.shutdown_drain_seconds` for active streams, then let the server stop.

    Return True if every stream finished before the deadline.
    """
    raise NotImplementedError


def main() -> None:
    """Build settings, the streamer (`build_streamer`), the app and the tracker, and run uvicorn
    so that SIGTERM triggers `shutdown_sequence` and uvicorn's own graceful shutdown does not
    close connections earlier (check `timeout_graceful_shutdown` against the drain time).

    PID 1 in the container must receive SIGTERM: the Dockerfile uses exec-form `CMD`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    main()
