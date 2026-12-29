
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Product

router = APIRouter(
    prefix="/api",
    tags=["Search"]
)


@router.get("/search")
def search_products(
    keyword: str = Query(..., min_length=1),
    db: Session = Depends(get_db)
):

    products = db.query(Product).filter(
        (Product.name.ilike(f"%{keyword}%")) |
        (Product.category.ilike(f"%{keyword}%"))
    ).all()

    return {
        "keyword": keyword,
        "total": len(products),
        "results": [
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
