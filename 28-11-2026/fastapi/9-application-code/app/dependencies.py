from typing import Annotated

from fastapi import Depends, Header, HTTPException, Query

from app.store import WORK_ORDERS


def get_store() -> dict[int, dict]:
    return WORK_ORDERS


StoreDep = Annotated[dict[int, dict], Depends(get_store)]


def pagination(
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
) -> dict[str, int]:
    return {"offset": offset, "limit": limit}


PaginationDep = Annotated[dict[str, int], Depends(pagination)]


def require_technician_header(x_technician_id: Annotated[str | None, Header()] = None) -> str:
    if not x_technician_id:
        raise HTTPException(status_code=401, detail="Missing X-Technician-Id header")
    return x_technician_id


TechnicianDep = Annotated[str, Depends(require_technician_header)]
