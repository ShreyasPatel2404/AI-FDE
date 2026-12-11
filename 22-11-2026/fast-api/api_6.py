# fastapi dev api_3.py
# Dependency Injection with Depends()

from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException, Query

app = FastAPI(title="Work-Order API")

WORK_ORDERS : dict[int,dict] = {
    1001: {"id": 1001, "machine_id": "CONV-07", "issue": "Belt slipping", "status": "OPEN"},
    1002: {"id": 1002, "machine_id": "PUMP-12", "issue": "Seal leak",     "status": "CLOSED"},
    1003: {"id": 1003, "machine_id": "CONV-07", "issue": "Motor noise",   "status": "OPEN"},
}

# SIMPLE DEPENDENCY
# A dependency is just a normal function.
# Nothing about this function says than i am dependency
# true --> CALL SITE, where an endpoint wraps it in Depends()
def get_store() -> dict[int,dict]:
    return WORK_ORDERS

# Alias
# Annotated[<type>, Depends(<function>)]
StoreDep = Annotated[dict[int,dict], Depends(get_store)]
# a : Annotated[str, Path(min_length=10)] = "abc"

@app.get("/work-orders/{work_order_id}")
def get_work_order(work_order_id: int, store: StoreDep):

    work_order = store.get(work_order_id)
    if work_order is None:
        raise HTTPException(status_code=404, detail="Work order not found")
    return work_order

# A GET request arrives for /work-orders/1001
# Fastapi --> store: StoreDep and notice that it needs to ber resolved first
# StoreDep --> Depends(get_store)
# FastAPI call get_store()
# the dict get_store() return is injected to store

# A DEPENDENCY WITH ITS OWN PARAMETERS - reusable pagination

def pagination(
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
) -> dict[str, int]:
    return {"offset": offset, "limit": limit}

PaginationDep = Annotated[dict[str, int], Depends(pagination)]

@app.get("/work-orders")
def list_work_orders(store: StoreDep, page: PaginationDep):
    items = list(store.values())
    start, end = page["offset"], page["offset"] + page["limit"]
    return {"total": len(items), "offset": page["offset"], "items": items[start:end]}
# curl http://localhost:8000/work-orders?offset=1&limit=2


# A DEPENDENCY THAT CAN REJECT THE REQUEST

def require_technician_header(x_technician_id: Annotated[str | None, Header()] = None) -> str:
    # Header() tells FastAPI to read this from the HTTP header
    # x_technician_id -> snake_case
    # x_technician_id -> value
    # "X-Technician-Id" -> url header --> standard header casing automatically
    if not x_technician_id:
        raise HTTPException(status_code=401, detail="Missing X-Technician-Id header")
    return x_technician_id

@app.delete("/work-orders/{work_order_id}", status_code=204)
def delete_work_order(
    work_order_id: int,
    store: StoreDep,
    technician_id: Annotated[str, Depends(require_technician_header)],
):
    if work_order_id not in store:
        raise HTTPException(status_code=404, detail="Work order not found")
    if technician_id in ["101VAB"]:
        del store[work_order_id]
    else:
        raise HTTPException(status_code=401, detail=f"Worker id {technician_id} not authorized for the opearation.")
    return None
