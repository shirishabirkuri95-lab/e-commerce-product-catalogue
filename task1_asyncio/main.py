import asyncio
import time
from fetcher import fetch_all_products

TOTAL_PRODUCTS = 15000

async def main():
    print(f"Fetching {TOTAL_PRODUCTS} products...")
    start = time.time()
    
    products = await fetch_all_products(TOTAL_PRODUCTS)
    
    end = time.time()
    print(f"Fetched: {len(products)} products")
    print(f"Time Taken: {end - start:.2f} seconds")
    print(f"Sample: {products[0]}")

if __name__ == "__main__":
    asyncio.run(main())
