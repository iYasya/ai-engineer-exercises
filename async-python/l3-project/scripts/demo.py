"""Demo run against the local go-httpbin from Task 1. Needs the server up; never run by pytest."""

from __future__ import annotations

from collections.abc import Sequence

DEFAULT_BASE_URL = "http://localhost:8080"
PATHS = ("/delay/1", "/delay/5", "/status/503")


def build_urls(base_url: str = DEFAULT_BASE_URL, count: int = 50) -> list[str]:
    """`count` URLs cycling through `PATHS` (a mix of fast, slow and always-failing)."""
    raise NotImplementedError


async def run(base_url: str = DEFAULT_BASE_URL, count: int = 50) -> None:
    """Fetch `build_urls(...)` with `fetch_all` and print the `BatchStats`."""
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """`python scripts/demo.py [--base-url URL] [--count 50]`; runs `run` with `asyncio.run`."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
