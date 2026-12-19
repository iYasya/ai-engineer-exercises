import asyncio
import logging
import re
import time

import httpx2
import pytest

from l2_tasks.task2_semaphore import fetch_all

# The contract these tests expect from task2_semaphore.py:
#
#   async def fetch_all(
#       client: httpx2.AsyncClient, url: str, times: int, limit: int
#   ) -> list[int]
#
# It sends `times` GET requests to `url` concurrently, never more than
# `limit` at once, and returns the status codes (any order). It logs through
# `logging.getLogger(__name__)`, and every log line about a request contains
# `in_flight=<n>`, the number of requests in flight at that moment.

LOGGER_NAME = "l2_tasks.task2_semaphore"
URL = "http://test/delay"

# Plain `pytest` cannot run `async def` tests: it would call the function,
# get a coroutine back and never await it. This marker hands every test in
# the module to pytest-asyncio, which runs each one inside an event loop.
pytestmark = pytest.mark.asyncio


class FakeServer:
    """A stand-in for httpbin that counts how many requests it holds at once.

    The count is taken on the "server" side, so it checks the limit without
    trusting the code under test to count correctly.
    """

    def __init__(self, delay: float, status: int = 200) -> None:
        self.delay = delay
        self.status = status
        self.in_flight = 0
        self.max_in_flight = 0
        self.calls = 0

    # MockTransport calls this for every request instead of going to the
    # network. Because it is `async def`, MockTransport awaits it, and the
    # `asyncio.sleep` below lets other requests run in the meantime, like a
    # real slow server.
    async def handle(self, request: httpx2.Request) -> httpx2.Response:
        self.calls += 1
        self.in_flight += 1
        self.max_in_flight = max(self.max_in_flight, self.in_flight)
        try:
            await asyncio.sleep(self.delay)
        finally:
            self.in_flight -= 1
        return httpx2.Response(self.status)

    def client(self) -> httpx2.AsyncClient:
        return httpx2.AsyncClient(transport=httpx2.MockTransport(self.handle))


async def test_sends_every_request_and_returns_their_statuses() -> None:
    server = FakeServer(delay=0.01)

    async with server.client() as client:
        statuses = await fetch_all(client, URL, times=12, limit=4)

    assert server.calls == 12
    assert statuses == [200] * 12


async def test_returns_non_200_statuses_as_they_are() -> None:
    # Task 1 counted the 200s; a 503 must come back as 503, not be dropped.
    server = FakeServer(delay=0.01, status=503)

    async with server.client() as client:
        statuses = await fetch_all(client, URL, times=3, limit=2)

    assert statuses == [503, 503, 503]


# `parametrize` runs the same test once per tuple; `ids` names the runs.
# limit=1 is the edge case: the semaphore must turn gather into a queue.
@pytest.mark.parametrize(
    ("times", "limit"), [(20, 5), (10, 1), (9, 3)], ids=["5", "1", "3"]
)
async def test_server_never_sees_more_than_limit_at_once(
    times: int, limit: int
) -> None:
    server = FakeServer(delay=0.02)

    async with server.client() as client:
        await fetch_all(client, URL, times=times, limit=limit)

    # `<= limit` proves the semaphore works; `== limit` proves the requests
    # still run concurrently instead of one by one.
    assert server.max_in_flight == limit


async def test_limit_above_times_runs_all_at_once() -> None:
    server = FakeServer(delay=0.02)

    async with server.client() as client:
        await fetch_all(client, URL, times=3, limit=10)

    assert server.max_in_flight == 3


async def test_requests_run_in_waves_of_limit() -> None:
    # 10 requests of 0.1 s with limit 5 make two waves: about 0.2 s.
    # One by one would take 1 s, all at once 0.1 s. The bounds are loose
    # so a busy machine does not fail the test.
    server = FakeServer(delay=0.1)

    async with server.client() as client:
        start = time.perf_counter()
        await fetch_all(client, URL, times=10, limit=5)
        elapsed = time.perf_counter() - start

    assert 0.19 <= elapsed < 0.4


async def test_logs_show_in_flight_never_above_limit(
    caplog: pytest.LogCaptureFixture,
) -> None:
    # caplog collects log records; INFO must be enabled for our logger,
    # otherwise logger.info() is filtered out before caplog sees it.
    caplog.set_level(logging.INFO, logger=LOGGER_NAME)
    server = FakeServer(delay=0.02)

    async with server.client() as client:
        await fetch_all(client, URL, times=15, limit=4)

    # Pull every `in_flight=<n>` number out of our logger's messages.
    counts = [
        int(match.group(1))
        for record in caplog.records
        if record.name == LOGGER_NAME
        and (match := re.search(r"in_flight=(\d+)", record.getMessage()))
    ]

    # At least one line per request, so every request shows up in the logs.
    assert len(counts) >= 15
    # The logs themselves show the limit holds, and that it is reached.
    assert max(counts) == 4
    assert all(0 <= n <= 4 for n in counts)
