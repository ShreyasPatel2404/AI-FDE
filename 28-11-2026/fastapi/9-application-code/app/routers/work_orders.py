from fastapi import APIRouter, HTTPException, status

from app.dependencies import PaginationDep, StoreDep, TechnicianDep
from app.schemas import WorkOrderCreate, WorkOrderOut, WorkOrderPage, WorkOrderUpdate
from app.store import next_id

router = APIRouter(prefix="/work-orders", tags=["Work Orders"])

# CREATE -----------------------------------------------------------------------------
@router.post("", response_model=WorkOrderOut, status_code=status.HTTP_201_CREATED)
def create_work_order(order: WorkOrderCreate, store: StoreDep):
    record_id = next_id()
    record = {"id": record_id, "status": "OPEN", "internal_notes": "", **order.model_dump()}
    store[record_id] = record
    return record

# curl -X POST /work-orders

# READ (list, paginated) --------------------------------------------------------------
@router.get("", response_model=WorkOrderPage)
def list_work_orders(store: StoreDep, page: PaginationDep):
    items = list(store.values())
    start, end = page["offset"], page["offset"] + page["limit"]
    return {
        "total": len(items),
        "offset": page["offset"],
        "limit": page["limit"],
        "items": items[start:end],
    }

# READ (one) ---------------------------------------------------------------------------
@router.get("/{work_order_id}", response_model=WorkOrderOut)
def get_work_order(work_order_id: int, store: StoreDep):
    record = store.get(work_order_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Work order not found")
    return record

# UPDATE (partial) ----------------------------------------------------------------------
@router.patch("/{work_order_id}", response_model=WorkOrderOut)
def update_work_order(work_order_id: int, patch: WorkOrderUpdate, store: StoreDep):
    if work_order_id not in store:
        raise HTTPException(status_code=404, detail="Work order not found")
    changes = patch.model_dump(exclude_unset=True)
    store[work_order_id].update(changes)
    return store[work_order_id]

# DELETE ----------------------------------------------------------------------------
@router.delete("/{work_order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_work_order(work_order_id: int, store: StoreDep, technician_id: TechnicianDep):
    if work_order_id not in store:
        raise HTTPException(status_code=404, detail="Work order not found")
    del store[work_order_id]
    return None
 