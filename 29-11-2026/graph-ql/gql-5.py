# n + 1
import strawberry
from strawberry.fastapi import GraphQLRouter, BaseContext
from strawberry.dataloader import DataLoader
from fastapi import FastAPI

PRODUCTS_DB = {
    9001: {"id": 9001, "name": "Work Gloves", "price": 12.5},
    9002: {"id": 9002, "name": "Safety Goggles", "price": 8.0},
    9003: {"id": 9003, "name": "Steel-Toe Boots", "price": 64.0},
}

ORDERS_DB = {
    501: {"id": 501, "customer_name": "Northfield Distribution", "item_product_ids": [9001, 9002]},
    502: {"id": 502, "customer_name": "Pike Street Hardware", "item_product_ids": [9003, 9001]},
    503: {"id": 503, "customer_name": "Rahul", "item_product_ids": [9002, 9003]},
}

db_call_count = 0


async def batch_load_product(product_ids: list[int]) -> list[dict]:
    global db_call_count
    db_call_count += 1
    print(f"[DB CALL #{db_call_count}] SELECT * FROM products WHERE id IN {tuple(product_ids)}")
    return [PRODUCTS_DB[pid] for pid in product_ids]

class GraphQLContext(BaseContext):
    def __init__(self) -> None:
        # initialise the data loader
        self.product_loader : DataLoader[int,dict]= DataLoader(load_fn=batch_load_product)

async def get_context() -> GraphQLContext:
    return GraphQLContext()

@strawberry.type # graph QL Object
class Product:
    id : int
    name : str
    price : float

@strawberry.type
class OrderItem:
    # product_id : strawberry.Private[int] # internal
    product_id : int

    @strawberry.field
    async def product(self, info : strawberry.Info) -> Product:
        # record = PRODUCTS_DB.get(self.product_id)
        # record = PRODUCTS_DB[self.product_id]
        loader : DataLoader[int, dict] = info.context.product_loader
        record = await loader.load(self.product_id)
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

    @strawberry.field
    def reset_counter_and_report(self) -> int:
        global db_call_count
        current = db_call_count
        db_call_count = 0
        return current

schema = strawberry.Schema(query=Query)
gql_router = GraphQLRouter(schema, context_getter=get_context)
# info  <- strawberry.Info

app = FastAPI(title="Retail Catalog API")
app.include_router(gql_router, prefix="/graphql")

"""
query {
  order(id: 501) {
    id customerName
    items {
      productId
      product {
        name, price
      }
    }
  }
 }
"""

"""
query {
  orders {
    id customerName
    items { 
      productId 
      product { name } 
    }
  }
 }
"""


"""
query {
    reset_counter_and_report
}
"""