import asyncio
import time

import httpx2

URL = "http://localhost:8080/delay/1"
TIMES = 50


async def fetch(client: httpx2.AsyncClient, url: str) -> int:
    response = await client.get(url)
    return response.status_code


async def sequential(client: httpx2.AsyncClient) -> list[int]:
    results = []
    for _ in range(TIMES):
        results.append(await fetch(client, URL))
    return results


async def concurrent(client: httpx2.AsyncClient) -> list[int]:
    coros = [fetch(client, URL) for _ in range(TIMES)]
    return await asyncio.gather(*coros)


async def main() -> None:
    async with httpx2.AsyncClient() as client:
        start_time = time.perf_counter()
        results = await sequential(client)
        end_time = time.perf_counter()
        success_results = sum(1 for result in results if result == 200)
        print(f"sequential: {end_time - start_time}s, success: {success_results}")

        start_time = time.perf_counter()
        results = await concurrent(client)
        end_time = time.perf_counter()
        success_results = sum(1 for result in results if result == 200)
        print(f"concurrent: {end_time - start_time}s, success: {success_results}")


if __name__ == "__main__":
    asyncio.run(main())
