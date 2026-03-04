from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import database_models
from database import engine, session
from models import Product

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

database_models.Base.metadata.create_all(bind=engine)


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def print_hi():
    # Use a breakpoint in the code line below to debug your script.
    return "Hi, PyCharm"  # Press Ctrl+F8 to toggle the breakpoint.


@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    # query to fetch products
    products = db.query(database_models.Product).all()
    return products


@app.get("/products/{product_id}")
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    product = (
        db.query(database_models.Product)
        .filter(database_models.Product.id == product_id)
        .first()
    )
    if product:
        return product
    return {"message": "Product not found"}


@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product


@app.put("/products/{product_id}")
def update_product(
    product_id: int, updated_product: Product, db: Session = Depends(get_db)
):
    product = (
        db.query(database_models.Product)
        .filter(database_models.Product.id == product_id)
        .first()
    )
    if product:
        for key, value in updated_product.model_dump().items():
            setattr(product, key, value)
        db.commit()
        return product
    return {"message": "Product not found"}


@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = (
        db.query(database_models.Product)
        .filter(database_models.Product.id == product_id)
        .first()
    )
    if product:
        db.delete(product)
        db.commit()
        return {"message": "Product deleted successfully"}
    return {"message": "Product not found"}
