# fastapi dev api_2.py
# PATH PARAM
from typing import Annotated
from fastapi import FastAPI, HTTPException, Path, Query


app = FastAPI(title="Work-Order API")

WORK_ORDERS = {
    1001: {"id": 1001, "machine_id": "CONV-07", "issue": "Belt slipping", "status": "OPEN"},
    1002: {"id": 1002, "machine_id": "PUMP-12", "issue": "Seal leak",     "status": "CLOSED"},
    1003: {"id": 1003, "machine_id": "CONV-07", "issue": "Motor noise",   "status": "OPEN"},
}

@app.get("/work-order/{work_order_id}")
def get_work_order(work_order_id):
    
    work_order = WORK_ORDERS.get(int(work_order_id))
    if work_order is None:
        raise HTTPException(status_code=404, detail="Worker not found.")
    return work_order
# http://127.0.0.1:8000/work-order/1000
# {"detail":"Worker not found."}

@app.get("/work-order-v2/{work_order_id}")
def get_work_order(work_order_id : int):
    work_order = WORK_ORDERS.get(work_order_id)
    if work_order is None:
        raise HTTPException(status_code=404, detail="Worker not found.")
    return work_order

@app.get("/work-order-v3/{work_order_id}")
def get_work_order(work_order_id : Annotated[int, Path(gt=1000)]):
    work_order = WORK_ORDERS.get(work_order_id)
    if work_order is None:
        raise HTTPException(status_code=404, detail="Worker not found.")
    return work_order
# http://127.0.0.1:8000/work-order-v3/1000

# curl http://127.0.0.1:8000/work-order-v3/1000

# open swagger -> http://127.0.0.1:8000/docs