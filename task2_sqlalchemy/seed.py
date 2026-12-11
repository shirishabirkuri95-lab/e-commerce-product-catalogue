from db import SessionLocal, init_db
from models import Product, Category, Seller
import random
def seed():
    init_db()
    session = SessionLocal()
    session.query(Product).delete()
    session.query(Category).delete()
    session.query(Seller).delete()
    cat = Category(name="Electronics")
    seller = Seller(name="Top Seller")
    session.add_all([cat, seller])
    session.commit()
    products = []
    for i in range(1, 15001):
        products.append(Product(name=f"Product {i}", price=round(random.uniform(99, 9999), 2), in_stock=True, category_id=cat.id, seller_id=seller.id))
        if len(products) == 1000:
            session.bulk_save_objects(products)
            session.commit()
            products = []
    print("Seeded 15,000 products!")
if __name__ == "__main__":
    seed()
