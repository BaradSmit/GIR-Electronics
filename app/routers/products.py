
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Product

router = APIRouter(
    prefix="/api/products",
    tags=["Products"]
)


@router.get("/")
def get_all_products(db: Session = Depends(get_db)):

    products = db.query(Product).all()

    return {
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


@router.get("/{product_id}")
def get_single_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "id": product.id,
        "name": product.name,
        "category": product.category,
        "price": product.price,
        "old_price": product.old_price,
        "tag": product.tag,
        "image": product.image
    }
