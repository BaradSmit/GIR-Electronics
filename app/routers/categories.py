
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Product

router = APIRouter(
    prefix="/api/categories",
    tags=["Categories"]
)


@router.get("/")
def get_all_categories(db: Session = Depends(get_db)):

    categories = db.query(Product.category).distinct().all()

    category_list = [item[0] for item in categories]

    return {
        "total": len(category_list),
        "categories": category_list
    }


@router.get("/{category_name}/products")
def get_category_products(
    category_name: str,
    db: Session = Depends(get_db)
):

    products = db.query(Product).filter(
        Product.category.ilike(category_name)
    ).all()

    return {
        "category": category_name,
        "total": len(products),
        "products": [
            {
                "id": p.id,
                "name": p.name,
                "category": p.category,
                "price": p.price,
                "old_price": p.old_price,
                "tag": p.tag,
                "image": p.image
            }
            for p in products
        ]
    }
