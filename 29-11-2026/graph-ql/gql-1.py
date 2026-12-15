# fastapi dev gql-1.py
# http://localhost:8000/graphql

import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter


PRODUCTS_DB = {
    9001: {"id": 9001, "name": "Work Gloves", "price": 12.5},
    9002: {"id": 9002, "name": "Safety Goggles", "price": 8.0},
    9003: {"id": 9003, "name": "Steel-Toe Boots", "price": 64.0},
}

@strawberry.type # graph QL Object
class Product:
    id : int
    name : str
    price : float

@strawberry.type # graph QL Object
class Query:
    # resolver
    # computes field's values when a client ask for it
     
    @strawberry.field
    def product(self, id: int) -> Product | None:
        product_record = PRODUCTS_DB.get(id)
        if not product_record:
            return None
        return Product(**product_record)


schema = strawberry.Schema(query=Query)
gql_router = GraphQLRouter(schema)

app = FastAPI()
app.include_router(gql_router, prefix="/graphql")

# query {
#  product(id: 9001) {
#    id name price
#  }
# }

# curl -X POST http://localhost:8000/graphql -H "Content-Type: application/json" -d "{\"query\": \"query { product(id: 9001) { id name price } }\"}"
# # curl -X POST http://localhost:8000/graphql -H "Content-Type: application/json" -d "{\"query\": \"query { product(id: 9001) { id price } }\"}"