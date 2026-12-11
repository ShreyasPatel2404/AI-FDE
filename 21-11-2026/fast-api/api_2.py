# fastapi dev api_1.py
from typing import Annotated
from fastapi import FastAPI, HTTPException, Path, Query


app = FastAPI(title="Work-Order API")

WORK_ORDERS = {
    1001: {"id": 1001, "machine_id": "CONV-07", "issue": "Belt slipping", "status": "OPEN"},
    1002: {"id": 1002, "machine_id": "PUMP-12", "issue": "Seal leak",     "status": "CLOSED"},
    1003: {"id": 1003, "machine_id": "CONV-07", "issue": "Motor noise",   "status": "OPEN"},
}

@app.get("/work-orders/{work_order_id}")
def get_work_order(
    work_order_id: Annotated[int, Path(gt=0)],
):
    work_order = WORK_ORDERS.get(work_order_id)
    if work_order is None:
        raise HTTPException(status_code=404, detail="Work order not found")
    return work_order