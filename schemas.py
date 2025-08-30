# schemas.py
from pydantic import BaseModel, Field, validator
from typing import Optional

class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    category: str
    price: float = Field(..., gt=0, description="Price must be positive")
    stock_quantity: int = Field(..., ge=0, description="Stock quantity cannot be negative")
    supplier_id: Optional[int] = None

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int
    low_stock: bool = False

    @validator('low_stock', always=True)
    def check_low_stock(cls, v, values):
        stock_quantity = values.get('stock_quantity', 0)
        return stock_quantity < 10

    class Config:
        orm_mode = True

class SupplierBase(BaseModel):
    name: str
    email: str

class SupplierCreate(SupplierBase):
    pass

class Supplier(SupplierBase):
    id: int

    class Config:
        orm_mode = True

class StockUpdate(BaseModel):
    stock_quantity: int = Field(..., ge=0, description="Stock quantity cannot be negative")
