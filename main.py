from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from db import SessionLocal, engine, Base
from models import ProductModel, SupplierModel
from schemas import Product, ProductCreate, Supplier, SupplierCreate, StockUpdate

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# GET all products
@app.get("/products", response_model=List[Product])
def read_products(db: Session = Depends(get_db)):
    return db.query(ProductModel).all()

# GET product by ID
@app.get("/products/{product_id}", response_model=Product)
def read_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(ProductModel).filter(ProductModel.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

# POST a new product
@app.post("/products", response_model=Product, status_code=201)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    # Validate price is positive
    if product.price <= 0:
        raise HTTPException(status_code=400, detail="Price must be positive")
    
    # Validate stock quantity is non-negative
    if product.stock_quantity < 0:
        raise HTTPException(status_code=400, detail="Stock quantity cannot be negative")
    
    db_product = ProductModel(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

# PUT update stock quantity
@app.put("/products/{product_id}/stock", response_model=Product)
def update_stock(product_id: int, stock_update: StockUpdate, db: Session = Depends(get_db)):
    product = db.query(ProductModel).filter(ProductModel.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Validate stock quantity is non-negative
    if stock_update.stock_quantity < 0:
        raise HTTPException(status_code=400, detail="Stock quantity cannot be negative")
    
    product.stock_quantity = stock_update.stock_quantity
    db.commit()
    db.refresh(product)
    return product

# GET all suppliers
@app.get("/suppliers", response_model=List[Supplier])
def read_suppliers(db: Session = Depends(get_db)):
    return db.query(SupplierModel).all()

# POST a new supplier
@app.post("/suppliers", response_model=Supplier, status_code=201)
def create_supplier(supplier: SupplierCreate, db: Session = Depends(get_db)):
    # Check if email already exists
    existing_supplier = db.query(SupplierModel).filter(SupplierModel.email == supplier.email).first()
    if existing_supplier:
        raise HTTPException(status_code=400, detail="Supplier with this email already exists")
    
    db_supplier = SupplierModel(**supplier.dict())
    db.add(db_supplier)
    db.commit()
    db.refresh(db_supplier)
    return db_supplier

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
