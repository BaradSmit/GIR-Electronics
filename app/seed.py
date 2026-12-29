from app.database import SessionLocal, Base, engine
from app.models import Product
from app.products_data import get_products

# Create tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()

try:
    existing_count = db.query(Product).count()

    if existing_count == 0:
        products = get_products()

        for item in products:
            product = Product(
                name=item["name"],
                category=item["category"],
                price=item["price"],
                old_price=item.get("old_price"),
                tag=item.get("tag"),
                image=item.get("image")
            )

            db.add(product)

        db.commit()
        print(f"{len(products)} products inserted successfully!")

    else:
        print(f"Database already contains {existing_count} products.")

finally:
    db.close()