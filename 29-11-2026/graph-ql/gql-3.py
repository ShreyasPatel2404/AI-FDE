# mutation
import strawberry
from strawberry.fastapi import GraphQLRouter
from fastapi import FastAPI
from strawberry.scalars import JSON

PRODUCTS_DB = {
    9001: {"id": 9001, "name": "Work Gloves", "price": 12.5},
    9002: {"id": 9002, "name": "Safety Goggles", "price": 8.0},
    9003: {"id": 9003, "name": "Steel-Toe Boots", "price": 64.0},
}

ORDERS_DB = {
    501: {"id": 501, "customer_name": "Northfield Distribution", "item_product_ids": [9001, 9002]},
    502: {"id": 502, "customer_name": "Pike Street Hardware", "item_product_ids": [9003, 9001]},
}

_next_order_id = 502

@strawberry.type # graph QL Object
class Product:
    id : int
    name : str
    price : float

@strawberry.type
class OrderItem:
    product_id : strawberry.Private[int] # internal
    # product_id : int

    @strawberry.field
    def product(self) -> Product:
        record = PRODUCTS_DB.get(self.product_id)
        return Product(**record)

@strawberry.type
class Order:
    id : int
    customer_name : str

    @strawberry.field
    def items(self) -> list[OrderItem]:
        order_record = ORDERS_DB[self.id]
        return [OrderItem(product_id=pid) for pid in order_record["item_product_ids"]]


@strawberry.type
class Query:

    @strawberry.field
    def order(self, id : int) -> Order | None:
        record = ORDERS_DB.get(id) # None
        if record is None:
            return None
        return Order(id=record["id"], customer_name=record["customer_name"])

    @strawberry.field
    def orders(self) -> list[Order]:
        return [Order(id=record["id"], customer_name=record["customer_name"]) for record in ORDERS_DB.values()]

# the GraphQL equivalent of a Pydantic request-body model
@strawberry.input
class CreateOrderInput:
    customer_name: str
    product_ids : list[int]

@strawberry.type
class Mutation:
    
    @strawberry.mutation
    def create_order(self, input:CreateOrderInput) -> JSON:
    # def create_order(self, input:CreateOrderInput) -> str:
    # def create_order(self, input:CreateOrderInput) -> Order:
        global _next_order_id
        for product_id in input.product_ids:
            if product_id not in PRODUCTS_DB:
                raise ValueError(f"Unknown product_id: {product_id}")

        _next_order_id +=1
        ORDERS_DB[_next_order_id] = {
            "id" : _next_order_id,
            "customer_name" : input.customer_name,
            "item_product_ids" : input.product_ids
        }
        # return Order(id=_next_order_id, customer_name=input.customer_name)
        return {f"{input.customer_name} order" : "Success"}
        # return "SUCCESS"


schema = strawberry.Schema(query=Query, mutation=Mutation)
gql_router = GraphQLRouter(schema)

app = FastAPI(title="Retail Catalog API")
app.include_router(gql_router, prefix="/graphql")

"""
query {
  order(id: 501) {
    id customerName
    items {
      product {
        name, price
      }
    }
  }
 }
"""

"""
query {
  order(id: 501) {id customerName items { product { name, price}}}
 }
"""

"""
query {
  orders {
    id customerName
    items {  
      product { name } 
    }
  }
 }
"""

"""
mutation {
  createOrder (
    input: {
    customerName : "Rohan", 
    productIds : [9001, 9003]
  }
)
}
"""