import asyncio
import time
from collections import Counter
import aiohttp

TARGET_URL = "http://localhost:80"
TOTAL_REQUESTS = 10000
CONCURRENCY_LIMIT = 5000

async def send_request(session: aiohttp.ClientSession, request_id: int):
    try:
        async with session.get(TARGET_URL) as response:
            await response.read()
            return response.status
    except Exception as e:
        return f"Error: {e}"

async def worker(session: aiohttp.ClientSession, queue: asyncio.Queue, results: list):
    while not queue.empty():
        req_id = await queue.get()
        status = await send_request(session, req_id)
        results.append(status)
        queue.task_done()

async def main():
    print("Запуск теста")

    queue = asyncio.Queue()
    for i in range(TOTAL_REQUESTS):
        queue.put_nowait(i)

    results = []
    timeout = aiohttp.ClientTimeout(total=10)

    start_time = time.monotonic()
    async with aiohttp.ClientSession(timeout=timeout) as session:
        workers = [
            asyncio.create_task(worker(session, queue, results))
            for _ in range(CONCURRENCY_LIMIT)
        ]
        await queue.join()
        for w in workers:
            w.cancel()

    total_time = time.monotonic() - start_time

    stats = Counter(results)
    success_count = stats.get(200, 0)
    failed_count = TOTAL_REQUESTS - success_count

    rps = TOTAL_REQUESTS / total_time

    print(f"Общее время выполнения: {total_time}")
    print(f"Успешные запросы: {success_count}/{TOTAL_REQUESTS}")
    print(f"RPS: {rps}")

if __name__ == "__main__":
    asyncio.run(main())
