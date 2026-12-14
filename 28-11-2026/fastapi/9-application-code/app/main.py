from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.work_orders import router as work_orders_router
from app.routers.dummy_test import router as test_router

app = FastAPI(title="Work Order API", version="1.0.0")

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

app.include_router(work_orders_router)
app.include_router(test_router)

@app.get("/")
def health_check():
    return {"status": "ok", "service": "work-order-api"}

# fastapi run main.py