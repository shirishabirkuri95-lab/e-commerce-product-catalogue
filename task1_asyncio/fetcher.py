import asyncio
import random

async def fetch_one_product(product_id: int):
    # Simulate API call delay
    await asyncio.sleep(0.01)
    if product_id % 1000 == 0:
        raise ValueError(f"Invalid product {product_id}")
    return {
        "id": product_id,
        "name": f"Product {product_id}",
        "price": round(random.uniform(99, 9999), 2),
        "category": "Electronics",
        "in_stock": True
    }

async def fetch_all_products(total: int):
    semaphore = asyncio.Semaphore(100)  # Limit concurrency

    async def safe_fetch(pid):
        async with semaphore:
            try:
                return await fetch_one_product(pid)
            except Exception as e:
                print(f"Error for {pid}: {e}")
                return None

    tasks = [safe_fetch(i) for i in range(1, total + 1)]
    results = await asyncio.gather(*tasks)
    # Filter None - Invalid data
    return [r for r in results if r is not None]
