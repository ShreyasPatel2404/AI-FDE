# fastapi dev api_3.py
# Response Body Validation

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Work-Order API")

WORK_ORDERS: dict[int, dict] = {
    1001: {
        "id": 1001,
        "machine_id": "CONV-07",
        "issue": "Belt slipping",
        "status": "OPEN",
        "internal_notes": "Supplier under contract dispute, do not mention to tech",
    },
    1002: {
            "id": 1002,
            "machine_id": "CONV-100",
            "issue": "Over heating",
            "status": "OPEN",
            "internal_notes": "do not mention to tech",
        }
}

class WorkOrderOut(BaseModel):
    id: int
    machine_id: str
    issue: str
    status: str

@app.get("/work-orders/{work_order_id}", response_model=WorkOrderOut)
def get_work_order(work_order_id: int):
    work_order = WORK_ORDERS.get(work_order_id)
    if work_order is None:
        raise HTTPException(status_code=404, detail="Work order not found")
    return work_order

@app.get("/work-orders", response_model=list[WorkOrderOut])
def list_work_orders():
    return list(WORK_ORDERS.values())

# Assignment
# create a api to delete a work order from its id
  

