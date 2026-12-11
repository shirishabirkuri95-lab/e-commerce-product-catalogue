# E-commerce Product Catalogue

Day 15 Task - Handle 15,000 Products efficiently.

## Task 1 - AsyncIO
- Fetch 15,000 products concurrently using `asyncio` + `aiohttp`
- Non-blocking IO, Semaphore for rate limiting
- Measure time taken vs sync version
- Handle timeout, retry, invalid data

## Task 2 - SQLAlchemy ORM
- Store 15,000 products using SQLAlchemy ORM
- Models: Product, Category, Seller
- Relationships: Category 1-to-Many Product, Seller 1-to-Many Product
- Migrations with Alembic style
- Bulk insert for performance

## How to Run
pip install -r requirements.txt
python task1_asyncio/main.py
python task2_sqlalchemy/seed.py

## Tech Used
Python, asyncio, aiohttp, SQLAlchemy, SQLite / PostgreSQL
