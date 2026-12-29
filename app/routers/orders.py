
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Order, OrderItem, CartItem, Product

router = APIRouter(
    prefix="/api/orders",
    tags=["Orders"]
)


class CheckoutRequest(BaseModel):
    customer_name: str
    phone: str
    email: EmailStr
    address: str


def get_numeric_price(value):
    cleaned = str(value).replace("₹", "").replace(",", "").strip()
    return float(cleaned)


# CHECKOUT API
@router.post("/checkout")
def checkout(order_data: CheckoutRequest):

    db: Session = SessionLocal()

    try:
        cart_items = db.query(CartItem, Product).join(
            Product,
            CartItem.product_id == Product.id
        ).all()

        if not cart_items:
            raise HTTPException(
                status_code=400,
                detail="Your cart is empty"
            )

        total = 0
        order_products = []

        for cart_item, product in cart_items:

            price = get_numeric_price(product.price)
            quantity = cart_item.quantity

            if quantity < 1 or price < 0:
                raise HTTPException(
                    status_code=400,
                    detail="Invalid cart item"
                )

            total += price * quantity

            order_products.append({
                "product": product,
                "price": price,
                "quantity": quantity
            })

        new_order = Order(
            customer_name=order_data.customer_name,
            phone=order_data.phone,
            email=str(order_data.email),
            address=order_data.address,
            total_amount=str(round(total, 2)),
            status="Pending"
        )

        db.add(new_order)
        db.flush()

        for item in order_products:

            product = item["product"]

            new_item = OrderItem(
                order_id=new_order.id,
                product_id=product.id,
                product_name=product.name,
                price=str(item["price"]),
                quantity=item["quantity"],
                image=product.image
            )

            db.add(new_item)

        db.query(CartItem).delete()

        db.commit()

        return {
            "message": "Order placed successfully!",
            "order_id": new_order.id,
            "customer_name": new_order.customer_name,
            "total_amount": new_order.total_amount,
            "status": new_order.status
        }

    except HTTPException:
        db.rollback()
        raise

    except Exception as error:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:
        db.close()


# GET ALL ORDERS
@router.get("/")
def get_all_orders():

    db: Session = SessionLocal()

    try:
        orders = db.query(Order).order_by(
            Order.id.desc()
        ).all()

        return [
            {
                "order_id": order.id,
                "customer_name": order.customer_name,
                "phone": order.phone,
                "email": order.email,
                "address": order.address,
                "total_amount": order.total_amount,
                "status": order.status,
                "created_at": order.created_at
            }
            for order in orders
        ]

    finally:
        db.close()


# GET ORDER BY ID
@router.get("/{order_id}")
def get_order_by_id(order_id: int):

    db: Session = SessionLocal()

    try:
        order = db.query(Order).filter(
            Order.id == order_id
        ).first()

        if not order:
            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )

        items = db.query(OrderItem).filter(
            OrderItem.order_id == order_id
        ).all()

        return {
            "order_id": order.id,
            "customer_name": order.customer_name,
            "phone": order.phone,
            "email": order.email,
            "address": order.address,
            "total_amount": order.total_amount,
            "status": order.status,
            "created_at": order.created_at,
            "items": [
                {
                    "product_id": item.product_id,
                    "product_name": item.product_name,
                    "price": item.price,
                    "quantity": item.quantity,
                    "image": item.image
                }
                for item in items
            ]
        }

    finally:
        db.close()
