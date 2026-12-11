# fastapi dev api_3.py
# PATH PARAM + QUERY PARAM + Both
from typing import Annotated
from fastapi import FastAPI, HTTPException, Path, Query


app = FastAPI(title="Work-Order API")

WORK_ORDERS = {
    1001: {"id": 1001, "machine_id": "CONV-07", "issue": "Belt slipping", "status": "OPEN"},
    1002: {"id": 1002, "machine_id": "PUMP-12", "issue": "Seal leak",     "status": "CLOSED"},
    1003: {"id": 1003, "machine_id": "CONV-07", "issue": "Motor noise",   "status": "OPEN"},
}


@app.get("/work-order/{work_order_id}")
def get_work_order(work_order_id : Annotated[int, Path(gt=1000)]):
    work_order = WORK_ORDERS.get(work_order_id)
    if work_order is None:
        raise HTTPException(status_code=404, detail="Worker not found.")
    return work_order

@app.get("/work-order")
# status & limit is not a part of URL
# fastapi parses them from the part of the URL after ?
def list_work_orders(
    status : Annotated[str | None, Query(min_length=4)] = None,
    limit : Annotated[int, Query(ge=0, le=50)] = 10
    ):

    result = list(WORK_ORDERS.values())

    if status is not None:
        result = [wo for wo in result if wo['status'] == status.upper()]
        # .upper # string operation
        # wo for wo in result -->list compresion

    return {"count" : len(result), "items" : result[:limit]}

# curl "http://localhost:8000/work-order?status=open&limit=2"

@app.get("/machines/{machine_id}/work-orders")
def list_work_orders_for_machine(
    machine_id: str,
    status: Annotated[str | None, Query(min_length=2)] = None,
):
    results = [wo for wo in WORK_ORDERS.values() if wo["machine_id"] == machine_id]
    if status is not None:
        results = [wo for wo in results if wo["status"] == status.upper()]
    return {"machine_id": machine_id, "count": len(results), "items": results}


