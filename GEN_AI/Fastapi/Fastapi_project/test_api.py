import httpx
import asyncio

async def test():
    async with httpx.AsyncClient(timeout=60.0) as client:
        r = await client.post(
            "http://127.0.0.1:8000/api/chat",
            json={"message": "Hello, say hi in one word", "history": []},
        )
        print(f"Status: {r.status_code}")
        print(f"Response: {r.text}")

asyncio.run(test())
