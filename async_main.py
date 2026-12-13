import asyncio

async def worker(name: str, delay: float) -> None:
    print(f"Задача {name} стартовала")
    await asyncio.sleep(delay)
    print(f"Задача {name} завершилась за {delay} сек")

async def main() -> None:
    tasks = [
        asyncio.create_task(worker("A", 1.5)),
        asyncio.create_task(worker("B", 1)),
        asyncio.create_task(worker("C", 2)),
    ]

    for task in tasks:
        await task

asyncio.run(main())
