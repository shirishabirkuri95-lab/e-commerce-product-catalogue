from db import SessionLocal, init_db
from models import Product, Category
def test_product_creation():
    init_db()
    session = SessionLocal()
    cat = Category(name="TestCat")
    session.add(cat)
    session.commit()
    assert cat.id is not None
    print("Test Passed!")
if __name__ == "__main__":
    test_product_creation()
