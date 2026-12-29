
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.database import Base, engine, SessionLocal
from app import models

from app.products_data import get_products

from app.routers.products import router as products_router
from app.routers.categories import router as categories_router
from app.routers.search import router as search_router
from app.routers.cart import router as cart_router
from app.routers.orders import router as orders_router


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent


# FastAPI application
app = FastAPI(
    title="GIR Electronics API",
    description="E-commerce Backend API",
    version="1.0.0"
)


# Create database tables
Base.metadata.create_all(bind=engine)


# Static files
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)


# HTML templates
templates = Jinja2Templates(
    directory=BASE_DIR / "templates"
)


# Register API routers
app.include_router(products_router)
app.include_router(categories_router)
app.include_router(search_router)
app.include_router(cart_router)
app.include_router(orders_router)


# Home page
@app.get("/")
def home(request: Request):

    db = SessionLocal()

    try:
        products = get_products()

        database_products = db.query(models.Product).all()

        product_id_map = {
            product.name.strip().lower(): product.id
            for product in database_products
        }

        for product in products:
            product_name = product.get("name", "").strip().lower()
            product["id"] = product_id_map.get(product_name)

        return templates.TemplateResponse(
            request=request,
            name="home.html",
            context={
                "products": products
            }
        )

    finally:
        db.close()


# Checkout page
@app.get("/checkout")
def checkout_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="checkout.html",
        context={}
    )


# Order Success page
@app.get("/order-success")
def order_success_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="order_success.html",
        context={}
    )
