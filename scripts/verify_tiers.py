import httpx
import json
import asyncio

async def test_tier(tier):
    print(f"\n--- Testing Tier: {tier} ---")
    url = "http://localhost:9999/v1/chat/completions"
    payload = {
        "model": tier,
        "messages": [{"role": "user", "content": "Say 'Tier check successful'"}],
        "stream": True
    }
    
    try:
        async with httpx.AsyncClient(timeout=None) as client:
            async with client.stream("POST", url, json=payload) as response:
                print(f"Status Code: {response.status_code}")
                async for line in response.aiter_lines():
                    if line.startswith("data: "):
                        data_str = line[6:]
                        if data_str == "[DONE]":
                            break
                        try:
                            data = json.loads(data_str)
                            received_model = data.get("model")
                            print(f"  Chunk model: {received_model}")
                            # Stop after first few chunks to keep it fast
                            if received_model == tier:
                                print(f"  ✅ Model spoofing verified for {tier}")
                                return True
                        except json.JSONDecodeError:
                            pass
    except Exception as e:
        print(f"  ❌ Error: {e}")
    return False

async def main():
    results = {}
    for tier in ["free", "premium", "paid"]:
        results[tier] = await test_tier(tier)
    
    print("\n--- Summary ---")
    for tier, status in results.items():
        print(f"{tier.capitalize()}: {'✅ Passed' if status else '❌ Failed'}")

if __name__ == "__main__":
    asyncio.run(main())
