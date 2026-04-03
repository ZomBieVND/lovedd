import aiohttp
import asyncio
import random
import time
from fake_useragent import UserAgent

URL = "https://example.com"   # 👉 đổi link
TOTAL_REQUESTS = 1000         # tổng request
CONCURRENT = 100             # số request chạy cùng lúc

ua = UserAgent()

results = []
success = 0
fail = 0

sem = asyncio.Semaphore(CONCURRENT)

async def fetch(session, i):
    global success, fail

    async with sem:
        headers = {
            "User-Agent": ua.random
        }

        await asyncio.sleep(random.uniform(0.1, 0.5))  # delay giống người thật

        start = time.time()

        try:
            async with session.get(URL, headers=headers, timeout=5) as res:
                end = time.time()
                duration = end - start

                results.append(duration)

                if res.status == 200:
                    success += 1
                else:
                    fail += 1

                print(f"[{i}] {res.status} - {round(duration,2)}s")

        except:
            fail += 1
            print(f"[{i}] FAIL")

async def main():
    global success, fail

    start_time = time.time()

    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, i) for i in range(TOTAL_REQUESTS)]
        await asyncio.gather(*tasks)

    end_time = time.time()

    # ===== STATS =====
    if results:
        avg = sum(results) / len(results)
        print("\n===== RESULT =====")
        print(f"Total: {TOTAL_REQUESTS}")
        print(f"Success: {success}")
        print(f"Fail: {fail}")
        print(f"Avg time: {round(avg,2)}s")
        print(f"Min: {round(min(results),2)}s")
        print(f"Max: {round(max(results),2)}s")
        print(f"Total time: {round(end_time - start_time,2)}s")

asyncio.run(main())