import asyncio


async def quote(delay):
    # 仅模拟天气查询等待，不接触网络
    await asyncio.sleep(delay)
    return 18


async def forecast(delays):
    for delay in delays:
        try:
            async with asyncio.timeout(0.02):
                return await quote(delay)
        except TimeoutError:
            continue
    raise TimeoutError("no forecast")


if __name__ == "__main__":
    print(asyncio.run(forecast([0.1, 0])))
