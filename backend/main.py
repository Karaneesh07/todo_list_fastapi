from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

from backend.models import Product
from backend.database import engine, get_db
import backend.database_models as database_models

app = FastAPI()

# ✅ CORS MUST BE FIRST (after app creation)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables
database_models.Base.metadata.create_all(bind=engine)


# ---------------- ROOT ----------------
@app.get("/")
def root():
    return {"message": "Hello World"}


# ---------------- GET ALL ----------------
@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    return db.query(database_models.Product).all()


# ---------------- GET BY ID ----------------
@app.get("/product/{product_id}")
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):

    product = db.query(database_models.Product)\
                .filter(database_models.Product.id == product_id)\
                .first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


# ---------------- CREATE ----------------
@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):

    new_product = database_models.Product(
        id=product.id,
        name=product.name,
        description=product.description,
        price=product.price,
        quantity=product.quantity
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


# ---------------- UPDATE ----------------
@app.put("/products/{product_id}")
def update_product(product_id: int, product: Product, db: Session = Depends(get_db)):

    existing = db.query(database_models.Product)\
                 .filter(database_models.Product.id == product_id)\
                 .first()

    if not existing:
        raise HTTPException(status_code=404, detail="Product not found")

    existing.name = product.name
    existing.description = product.description
    existing.price = product.price
    existing.quantity = product.quantity

    db.commit()
    db.refresh(existing)

    return existing


# ---------------- DELETE ----------------
@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):

    product = db.query(database_models.Product)\
                .filter(database_models.Product.id == product_id)\
                .first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()

    return {"message": "Product deleted successfully"}