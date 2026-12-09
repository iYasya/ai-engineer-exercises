"""Error taxonomy: every provider error is mapped to one of these, so retry and fallback
decisions never look at SDK exception types."""

from __future__ import annotations


class GatewayError(Exception):
    retryable: bool = False


class RateLimited(GatewayError):
    """429. `retry_after` from the header, in seconds, when the provider sent one."""

    retryable = True

    def __init__(self, message: str, retry_after: float | None = None) -> None:
        super().__init__(message)
        self.retry_after = retry_after


class ProviderUnavailable(GatewayError):
    """5xx or a connection error."""

    retryable = True


class ProviderTimeout(GatewayError):
    retryable = True


class StreamBroken(GatewayError):
    """The stream ended without its final event. Retryable only before any chunk was
    yielded to the caller; after that the gateway must surface it."""

    retryable = True


class InvalidRequest(GatewayError):
    """4xx other than 429: a bug on our side, never retried or failed over."""


class AllProvidersFailed(GatewayError):
    def __init__(self, errors: list[GatewayError]) -> None:
        super().__init__(f"all {len(errors)} routes failed")
        self.errors = errors
