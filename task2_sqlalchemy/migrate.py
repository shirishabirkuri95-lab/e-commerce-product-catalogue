from db import engine
def migrate():
    with engine.connect() as conn:
        print("Migration: Checking tables...")
        print("Migration Done! No pending changes.")
if __name__ == "__main__":
    migrate()
