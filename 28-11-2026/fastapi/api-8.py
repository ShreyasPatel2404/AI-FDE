# CORS MIDDLEWARE

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Work Order API")

ALLOWED_ORIGINS = [
    "http://localhost:5173", # react application
    "http://127.0.0.1:5173", # react application
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["GET", "POST", "PATCH", "DELETE"],
    allow_headers=["Content-Type", "X-Technician-Id"],
)


@app.get("/work-orders")
def list_work_orders():
    return {"items": [{"id": 1001, "status": "OPEN"}]}

# curl http://127.0.0.1:8000/work-orders
