from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Product, CartItem

router = APIRouter(
    prefix="/api/cart",
    tags=["Shopping Cart"]
)


@router.post("/{product_id}")
def add_to_cart(
    product_id: int,
    db: Session = Depends(get_db)
):
    """Add one unit of a product to the shopping cart."""
    product = db.query(Product).filter(Product.id == product_id).first()

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    cart_item = db.query(CartItem).filter(
        CartItem.product_id == product_id
    ).first()

    if cart_item:
        cart_item.quantity += 1
    else:
        cart_item = CartItem(product_id=product_id, quantity=1)
        db.add(cart_item)

    db.commit()
    db.refresh(cart_item)

    return {
        "message": "Product added to cart",
        "product_id": product_id,
        "quantity": cart_item.quantity
    }


@router.get("/")
def get_cart(db: Session = Depends(get_db)):
    """Return cart items with the product details needed by the website."""
    rows = (
        db.query(CartItem, Product)
        .join(Product, Product.id == CartItem.product_id)
        .all()
    )

    cart = []
    for item, product in rows:
        cart.append({
            "product_id": product.id,
            "name": product.name,
            "category": product.category,
            "price": product.price,
            "old_price": product.old_price,
            "tag": product.tag,
            "image": product.image,
            "quantity": item.quantity
        })

    return {
        "total_items": sum(item[0].quantity for item in rows),
        "cart": cart
    }


@router.put("/{product_id}")
def update_cart_quantity(
    product_id: int,
    quantity: int,
    db: Session = Depends(get_db)
):
    """Set the quantity of a product already in the cart."""
    if quantity < 1:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be at least 1. Use DELETE to remove an item."
        )

    cart_item = db.query(CartItem).filter(
        CartItem.product_id == product_id
    ).first()

    if cart_item is None:
        raise HTTPException(status_code=404, detail="Cart item not found")

    cart_item.quantity = quantity
    db.commit()
    db.refresh(cart_item)

    return {
        "message": "Cart quantity updated",
        "product_id": product_id,
        "quantity": cart_item.quantity
    }


@router.delete("/{product_id}")
def remove_from_cart(
    product_id: int,
    db: Session = Depends(get_db)
):
    """Remove one product completely from the cart."""
    cart_item = db.query(CartItem).filter(
        CartItem.product_id == product_id
    ).first()

    if cart_item is None:
        raise HTTPException(status_code=404, detail="Cart item not found")

    db.delete(cart_item)
    db.commit()

    return {
        "message": "Product removed from cart",
        "product_id": product_id
    }
