from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Priority = Literal["LOW", "MEDIUM", "HIGH"]
Status = Literal["OPEN", "IN_PROGRESS", "CLOSED"]

class WorkOrderCreate(BaseModel):
    machine_id: str = Field(min_length=2, max_length=20)
    issue: str = Field(min_length=5, max_length=300)
    priority: Priority = "MEDIUM"

class WorkOrderUpdate(BaseModel):
    issue: str | None = Field(default=None, min_length=5, max_length=300)
    priority: Priority | None = None
    status: Status | None = None

class WorkOrderOut(BaseModel):
    id: int
    machine_id: str
    issue: str
    priority: Priority
    status: Status

class WorkOrderPage(BaseModel):
    total: int
    offset: int
    limit: int
    items: list[WorkOrderOut]
