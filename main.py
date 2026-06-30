from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class Product(BaseModel):
    name : str = Field(..., min_length=1)
    price : float = Field(...)
    

@app.post("/products")
def create_product(new_product: Product):
    products.append(new_product.model_dump())
    return {
        "message": "Thêm sản phẩm thành công",
        "data": new_product
    }

@app.get("/products")
def get_product():
    return products

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"]== product_id:
            products.remove(product)
            return {
        "message": "Xóa sản phẩm thành công"
        }
    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )