from fastapi import FastAPI, HTTPException
from typing import List
from pydantic import BaseModel

app = FastAPI()

class Product(BaseModel):
    id: int
    name: str
    stock: int

products = []

# Initialize products with some data
for i in range(1, 6):
    products.append({"id": i, "name": f"Product {i}", "stock": 10})

@app.get("/products")
def get_products() -> List[dict]:
    return products

@app.post("/products")
def create_product(product: Product):
    product_dict = product.dict()
    product_dict["id"] = len(products) + 1
    products.append(product_dict)
    return {"message": "Created"}

@app.put("/products/{product_id}/stock")
def update_stock(product_id: int, quantity: int):
    for product in products:
        if product["id"] == product_id:
            product["stock"] = quantity
            return {"message": "Updated"}
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for i, product in enumerate(products):
        if product["id"] == product_id:
            products.pop(i)
            return {"message": "Deleted"}
    raise HTTPException(status_code=404, detail="Product not found")