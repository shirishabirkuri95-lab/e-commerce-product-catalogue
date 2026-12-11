import asyncio
from fetcher import fetch_all_products

def test_fetch_100_products():
    products = asyncio.run(fetch_all_products(100))
    assert len(products) > 90
    assert products[0]["id"] == 1

def test_invalid_data_filtered():
    products = asyncio.run(fetch_all_products(1000))
    # 1000th product is invalid, so should be filtered
    assert all(p is not None for p in products)
