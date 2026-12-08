import asyncio
import httpx

async def fetch_data(url):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://api.github.com"
        )
        print(response.status_code)

async def main():
    urls = [
        "https://api.github.com",
        "https://httpbin.org/get",
        "https://jsonplaceholder.typicode.com/posts/1"
    ]
    results= await asyncio.gather(
    *(fetch_data(url) for url in urls)
    )

    print(results)

asyncio.run(main())