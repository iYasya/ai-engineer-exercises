import asyncio
import logging
import random
from collections.abc import Callable

import httpx2

logger = logging.getLogger(__name__)

URL_5 = "http://localhost:8080/delay/5"
URL_503 = "http://localhost:8080/status/503"


def full_jitter(backoff: float) -> float:
    return random.uniform(0.0, backoff)


async def fetch_with_retry(
    client: httpx2.AsyncClient,
    url: str,
    *,
    attempts: int = 3,
    timeout: float = 2.0,
    base_delay: float = 0.5,
    jitter: Callable[[float], float] = full_jitter,
) -> int:
    for current_attempt in range(1, attempts + 1):
        if current_attempt == 1:
            delay = 0.0
        else:
            delay = jitter(base_delay * 2 ** (current_attempt - 2))
        logger.info("attempt=%d delay=%.2f", current_attempt, delay)
        await asyncio.sleep(delay)
        try:
            async with asyncio.timeout(timeout):
                response = await client.get(url)
            response.raise_for_status()
            break
        except (TimeoutError, httpx2.TransportError) as err:
            if current_attempt == attempts:
                logger.error("url=%s, error=%s", url, err)
                raise
            logger.warning("current attempt=%d, error=%s", current_attempt, err)
        except httpx2.HTTPStatusError as err:
            if err.response.status_code < 500:
                logger.error("url=%s, error=%s", url, err)
                raise
            if current_attempt == attempts:
                logger.error("url=%s, error=%s", url, err)
                raise
            logger.warning("current attempt=%d, error=%s", current_attempt, err)

    return response.status_code


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    async with httpx2.AsyncClient() as client:
        coros = [fetch_with_retry(client, URL_5), fetch_with_retry(client, URL_503)]
        await asyncio.gather(*coros, return_exceptions=True)


if __name__ == "__main__":
    asyncio.run(main())
