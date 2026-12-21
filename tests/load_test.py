
import asyncio
import time
import httpx


URL = "http://127.0.0.1:8000/predict"


async def send_request(client, request_id):

    payload = {
        "text": f"I love Python programming {request_id}"
    }

    start = time.perf_counter()

    try:

        response = await client.post(
            URL,
            json=payload
        )

        latency = (
            time.perf_counter() - start
        ) * 1000

        return {
            "request_id": request_id,
            "status": response.status_code,
            "latency_ms": round(latency, 2)
        }

    except Exception as error:

        return {
            "request_id": request_id,
            "error": str(error)
        }


async def main():

    number_of_requests = 20

    async with httpx.AsyncClient(
        timeout=120
    ) as client:

        start = time.perf_counter()

        tasks = [
            send_request(client, i)
            for i in range(number_of_requests)
        ]

        results = await asyncio.gather(*tasks)

        total_time = (
            time.perf_counter() - start
        )

        for result in results:
            print(result)

        print("\nTotal requests:", number_of_requests)

        print(
            "Total execution time:",
            round(total_time, 2),
            "seconds"
        )


if __name__ == "__main__":
    asyncio.run(main())
