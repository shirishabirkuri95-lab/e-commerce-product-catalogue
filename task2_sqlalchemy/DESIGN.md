# Task 2 - Design Notes - SQLAlchemy ORM
## Why ORM?
SQL direct ga rayakunda, Python Class tho DB handle cheyochu.
## Relationships
- Category 1-to-Many Product
- Seller 1-to-Many Product
## Performance
- bulk_save_objects - 1000 choppuna insert - Fast
## Migrations
- Real project lo Alembic vadali. Ikkada migrate.py lo example icham.
