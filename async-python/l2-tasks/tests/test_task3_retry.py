import asyncio
import logging
import re
import time

import httpx2
import pytest

from l2_tasks.task3_retry import fetch_with_retry

# The contract these tests expect from task3_retry.py:
#
#   async def fetch_with_retry(
#       client: httpx2.AsyncClient,
#       url: str,
#       *,
#       attempts: int = 3,
#       timeout: float = 2.0,
#       base_delay: float = 0.5,
#       jitter: Callable[[float], float] = <full jitter>,
#   ) -> int
#
# - Every attempt runs inside `asyncio.timeout(timeout)`.
# - Retried: TimeoutError, 5xx responses, httpx2.TransportError (e.g. a
#   refused connection). Not retried: 4xx, it raises at once.
# - Before attempt n (n >= 2) it sleeps `jitter(base_delay * 2 ** (n - 2))`:
#   base_delay, then 2 * base_delay, ... `jitter` gets that backoff and
#   returns the actual delay; the default is "full jitter", a random value
#   between 0 and the backoff. No sleep after the last attempt.
# - Success (2xx) returns the status code. Any other status raises through
#   `response.raise_for_status()` (3xx too, as redirects are not followed).
# - After the last failed attempt it re-raises that attempt's error:
#   TimeoutError for a timeout, httpx2.HTTPStatusError for a bad status
#   (`response.raise_for_status()` raises exactly that).
# - Logs through `logging.getLogger(__name__)`: one line per attempt that
#   contains `attempt=<n>` and `delay=<seconds, 2 decimals>` (delay=0.00 for
#   the first attempt), and one ERROR line for the final failure.

LOGGER_NAME = "l2_tasks.task3_retry"
URL = "http://test/flaky"

pytestmark = pytest.mark.asyncio


def no_jitter(backoff: float) -> float:
    """Sleeps exactly the backoff, so the delays in a test are known."""
    return backoff


class FakeServer:
    """Answers each call with the next item of a script.

    A script item is either a status code, `"slow"` (the answer takes far
    longer than any timeout in these tests) or `"refuse"` (the connection
    fails before any answer). The last item repeats once the script runs out.
    """

    def __init__(self, *script: int | str) -> None:
        self.script = script
        self.calls = 0

    async def handle(self, request: httpx2.Request) -> httpx2.Response:
        step = self.script[min(self.calls, len(self.script) - 1)]
        self.calls += 1
        if step == "slow":
            # Only asyncio.timeout can stop this: MockTransport ignores the
            # client's own timeout settings.
            await asyncio.sleep(10)
            return httpx2.Response(200)
        if step == "refuse":
            raise httpx2.ConnectError("connection refused", request=request)
        assert isinstance(step, int)
        return httpx2.Response(step, request=request)

    def client(self) -> httpx2.AsyncClient:
        return httpx2.AsyncClient(transport=httpx2.MockTransport(self.handle))


class JitterSpy:
    """A jitter that records which backoffs it was asked about."""

    def __init__(self) -> None:
        self.backoffs: list[float] = []

    def __call__(self, backoff: float) -> float:
        self.backoffs.append(backoff)
        return 0.0  # do not actually wait


async def test_success_on_first_attempt_does_not_retry() -> None:
    server = FakeServer(200)
    spy = JitterSpy()

    async with server.client() as client:
        status = await fetch_with_retry(client, URL, jitter=spy)

    assert status == 200
    assert server.calls == 1
    assert spy.backoffs == []  # no retry, so no delay was computed


async def test_retries_5xx_until_success() -> None:
    server = FakeServer(503, 503, 200)
    spy = JitterSpy()

    async with server.client() as client:
        status = await fetch_with_retry(client, URL, base_delay=0.5, jitter=spy)

    assert status == 200
    assert server.calls == 3
    # Exponential: the backoff doubles before every new attempt.
    assert spy.backoffs == [0.5, 1.0]


async def test_gives_up_after_attempts_and_raises_the_last_error() -> None:
    server = FakeServer(503)
    spy = JitterSpy()

    async with server.client() as client:
        # pytest.raises fails the test unless this exact error comes out.
        with pytest.raises(httpx2.HTTPStatusError) as caught:
            await fetch_with_retry(client, URL, base_delay=0.5, jitter=spy)

    assert caught.value.response.status_code == 503
    assert server.calls == 3
    # Two delays for three attempts: nothing is computed after the last one.
    assert spy.backoffs == [0.5, 1.0]


async def test_attempts_is_a_parameter() -> None:
    server = FakeServer(500)
    spy = JitterSpy()

    async with server.client() as client:
        with pytest.raises(httpx2.HTTPStatusError):
            await fetch_with_retry(client, URL, attempts=5, base_delay=0.1, jitter=spy)

    assert server.calls == 5
    assert spy.backoffs == pytest.approx([0.1, 0.2, 0.4, 0.8])


async def test_does_not_retry_4xx() -> None:
    # A 404 stays a 404 however often you ask: retrying it wastes time.
    server = FakeServer(404)

    async with server.client() as client:
        with pytest.raises(httpx2.HTTPStatusError) as caught:
            await fetch_with_retry(client, URL, jitter=JitterSpy())

    assert caught.value.response.status_code == 404
    assert server.calls == 1


async def test_retries_transport_errors() -> None:
    server = FakeServer("refuse", "refuse", 200)

    async with server.client() as client:
        status = await fetch_with_retry(client, URL, jitter=JitterSpy())

    assert status == 200
    assert server.calls == 3


async def test_timeout_cuts_every_attempt_and_raises_timeout_error() -> None:
    server = FakeServer("slow")

    async with server.client() as client:
        start = time.perf_counter()
        with pytest.raises(TimeoutError):
            await fetch_with_retry(
                client, URL, timeout=0.05, base_delay=0.01, jitter=no_jitter
            )
        elapsed = time.perf_counter() - start

    assert server.calls == 3
    # 3 × 0.05 s of timeouts + 0.01 + 0.02 s of delays ≈ 0.18 s. Without
    # asyncio.timeout every attempt would hang for the full 10 s.
    assert elapsed < 1.0


async def test_timeout_is_per_attempt_not_total() -> None:
    # The first answer hangs, the second is quick: the second attempt gets
    # a fresh timeout and succeeds.
    server = FakeServer("slow", 200)

    async with server.client() as client:
        status = await fetch_with_retry(
            client, URL, timeout=0.05, base_delay=0.01, jitter=no_jitter
        )

    assert status == 200
    assert server.calls == 2


async def test_sleeps_the_delays_and_not_after_the_last_attempt() -> None:
    # Delays 0.1 + 0.2 = 0.3 s. A sleep after the last attempt would add
    # 0.4 s more; a missing sleep would make it near 0.
    server = FakeServer(503)

    async with server.client() as client:
        start = time.perf_counter()
        with pytest.raises(httpx2.HTTPStatusError):
            await fetch_with_retry(client, URL, base_delay=0.1, jitter=no_jitter)
        elapsed = time.perf_counter() - start

    assert 0.29 <= elapsed < 0.6


def attempt_lines(caplog: pytest.LogCaptureFixture) -> list[tuple[int, float]]:
    """Pull (attempt, delay) out of every attempt line of our logger."""
    found = []
    for record in caplog.records:
        if record.name != LOGGER_NAME:
            continue
        message = record.getMessage()
        attempt = re.search(r"attempt=(\d+)", message)
        delay = re.search(r"delay=(\d+\.\d{2})\b", message)
        if attempt and delay:
            found.append((int(attempt.group(1)), float(delay.group(1))))
    return found


async def test_logs_each_attempt_with_its_delay_then_the_final_error(
    caplog: pytest.LogCaptureFixture,
) -> None:
    caplog.set_level(logging.INFO, logger=LOGGER_NAME)
    server = FakeServer(503)

    async with server.client() as client:
        with pytest.raises(httpx2.HTTPStatusError):
            await fetch_with_retry(client, URL, base_delay=0.01, jitter=no_jitter)

    assert attempt_lines(caplog) == [(1, 0.0), (2, 0.01), (3, 0.02)]

    # The final failure is one ERROR line, and it comes last.
    ours = [r for r in caplog.records if r.name == LOGGER_NAME]
    errors = [r for r in ours if r.levelno == logging.ERROR]
    assert len(errors) == 1
    assert ours[-1] is errors[0]


async def test_default_jitter_stays_between_zero_and_the_backoff(
    caplog: pytest.LogCaptureFixture,
) -> None:
    # No jitter is passed, so the default (random) one runs. Its exact
    # values are unknown; only their range can be checked.
    caplog.set_level(logging.INFO, logger=LOGGER_NAME)
    server = FakeServer(503)

    async with server.client() as client:
        with pytest.raises(httpx2.HTTPStatusError):
            await fetch_with_retry(client, URL, base_delay=0.02)

    [(_, first), (_, second), (_, third)] = attempt_lines(caplog)
    assert first == 0.0
    assert 0.0 <= second <= 0.02
    assert 0.0 <= third <= 0.04
