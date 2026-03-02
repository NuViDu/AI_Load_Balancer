import httpx
import time
import asyncio
import statistics

async def measure_request(client, tier="free"):
    url = "http://localhost:9999/v1/chat/completions"
    payload = {
        "model": tier,
        "messages": [{"role": "user", "content": "Short test"}],
        "stream": True
    }
    
    start = time.perf_counter()
    try:
        async with client.stream("POST", url, json=payload) as response:
            first_byte_time = None
            total_chunks = 0
            async for chunk in response.aiter_bytes():
                if first_byte_time is None:
                    first_byte_time = time.perf_counter() - start
                total_chunks += 1
            duration = time.perf_counter() - start
            return {
                "duration": duration,
                "ttfb": first_byte_time,
                "chunks": total_chunks,
                "status": response.status_code
            }
    except Exception as e:
        print(f"Error: {e}")
        return None

async def main():
    print("🚀 Starting Benchmark...")
    results = []
    async with httpx.AsyncClient(timeout=None) as client:
        # Warmup
        await measure_request(client)
        
        for i in range(5):
            print(f"Test {i+1}/5...")
            res = await measure_request(client)
            if res:
                results.append(res)
            await asyncio.sleep(0.5)
            
    if results:
        durations = [r["duration"] for r in results]
        ttfbs = [r["ttfb"] for r in results]
        print("\n--- Results ---")
        print(f"Avg Duration: {statistics.mean(durations):.3f}s")
        print(f"Avg TTFB (Time to First Byte): {statistics.mean(ttfbs):.3f}s")
        print(f"Min Duration: {min(durations):.3f}s")
        print(f"Max Duration: {max(durations):.3f}s")

if __name__ == "__main__":
    asyncio.run(main())
