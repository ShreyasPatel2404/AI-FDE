# fastapi dev api_3.py
# Pydantic data validation

from typing import Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Work-Order API")

WORK_ORDERS: dict[int, dict] = {}
''' {
    1001 : { machine_id : v, issue : v, priority : v}
}
'''
_next_id = 1000

# client -> machine_id, issue, priority
# priority -> 4, urgent, low, medium
# priority : LOW, MEDIUM , HIGH

# pydantic model is a class whose attributes are type-annotated fields
class WorkOrderCreate(BaseModel):
    machine_id : str = Field(min_length=2, max_length=20)
    issue : str = Field(min_length=5, max_length=200)
    priority : Literal["LOW", "MEDIUM" , "HIGH"] = "MEDIUM"
    # abc_12 : str | None = None


@app.post("/work-orders", status_code=201)
def create_word_order(order : WorkOrderCreate):
    global _next_id
    _next_id += 1
    record = {"id" : _next_id, "status" : "OPEN", **order.model_dump()}
    # model_dump converts pydantic object into a plain python dict
    WORK_ORDERS[_next_id] = record
    return record


class WorkOrderUpdate(BaseModel):
    issue: str | None = Field(default=None, min_length=5, max_length=300)
    priority: Literal["LOW", "MEDIUM", "HIGH"] | None = None
    status: Literal["OPEN", "IN_PROGRESS", "CLOSED"] | None = None

@app.patch("/work-orders/{work_order_id}")
def update_work_order(work_order_id : int, patch : WorkOrderUpdate):

    if work_order_id not in WORK_ORDERS:
        raise HTTPException(status_code=404, detail="Work order not found")

    print(patch.model_dump())
    changes = patch.model_dump(exclude_unset=True)
    # model_dump converts pydantic object into a plain python dict
    WORK_ORDERS[work_order_id].update(changes)
    return WORK_ORDERS[work_order_id]

