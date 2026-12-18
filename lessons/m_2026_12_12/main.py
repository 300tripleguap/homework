import asyncio


async def fetch_item(name: str, delay: float) -> str:
    print(f"Старт: {name}")
    await asyncio.sleep(delay)  # Имитация ожидания сети или диска
    return f"Готово: {name}"


async def main() -> None:
    results = await asyncio.gather(
        fetch_item("задача 1", 5),
        fetch_item("задача 2", 5),
        fetch_item("задача 3", 5),
    )
    print(results)


if __name__ == "__main__":
    asyncio.run(main())
