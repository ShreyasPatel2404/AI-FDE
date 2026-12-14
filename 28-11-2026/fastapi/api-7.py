# API VERSIONING

from typing import Annotated
from fastapi import APIRouter, FastAPI, Header

app = FastAPI(title="Retail Catalog API")

PRODUCTS_DB = {
    9001: {"id": 9001, "name": "Work Gloves", "price_amount": 12.5, "currency": "USD"},
    9002: {"id": 9002, "name": "Safety Goggles", "price_amount": 8.0, "currency": "USD"},
}

def to_v1_shape(record: dict) -> dict:
    return {"id": record["id"], "name": record["name"], "price": record["price_amount"]}

def to_v2_shape(record: dict) -> dict:
      return {
        "id": record["id"],
        "name": record["name"],
        "price": {"amount": record["price_amount"], "currency": record["currency"]},
    }

# APPROACH A: URL-BASED VERSIONING
v1_router = APIRouter(prefix="/v1")
v2_router = APIRouter(prefix="/v2")

@v1_router.get("/products/{product_id}")
def get_product_v1(product_id : int):
     return to_v1_shape(PRODUCTS_DB[product_id])

@v2_router.get("/products/{product_id}")
def get_product_v2(product_id : int):
     return to_v2_shape(PRODUCTS_DB[product_id])

# http://localhost:8000/products/9001 > wrong

# http://localhost:8000/v1/products/9001 > correct

# http://localhost:8000/v2/products/9001 > correct

app.include_router(v1_router)
app.include_router(v2_router)

# APPROACH B: HEADER-BASED VERSIONING
@app.get("/products/{product_id}")
def get_product_versioned(
    product_id: int,
    api_version: Annotated[str, Header()] = "1",
):
    record = PRODUCTS_DB[product_id]
    if api_version == '2':
         return to_v2_shape(record)
    return to_v1_shape(record)

'''
curl -H "Api-Version: 2" http://localhost:8000/products/9001
'''
