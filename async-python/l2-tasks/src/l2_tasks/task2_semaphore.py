import asyncio
import logging
import time
from dataclasses import dataclass

import httpx2

logger = logging.getLogger(__name__)

URL = "http://localhost:8080/delay/1"
TIMES = 50
LIMIT = 10


@dataclass
class Counter:
    in_flight: int = 0


async def fetch(
    semaphore: asyncio.Semaphore,
    client: httpx2.AsyncClient,
    url: str,
    index: int,
    counter: Counter,
) -> int:
    async with semaphore:
        counter.in_flight += 1
        logger.info("request started: %d, in_flight=%d", index, counter.in_flight)
        try:
            response = await client.get(url)
        finally:
            counter.in_flight -= 1
            logger.info("request finished: %d, in_flight=%d", index, counter.in_flight)
        return response.status_code


async def fetch_all(
    client: httpx2.AsyncClient, url: str, times: int, limit: int
) -> list[int]:
    semaphore = asyncio.Semaphore(limit)
    counter = Counter()
    return await asyncio.gather(
        *(fetch(semaphore, client, url, index, counter) for index in range(times))
    )


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    async with httpx2.AsyncClient() as client:
        start_time = time.perf_counter()
        results = await fetch_all(client, URL, TIMES, LIMIT)
        end_time = time.perf_counter()
        success_results = sum(1 for result in results if result == 200)
        print(f"semaphore: {end_time - start_time}s, success: {success_results}")


if __name__ == "__main__":
    asyncio.run(main())
