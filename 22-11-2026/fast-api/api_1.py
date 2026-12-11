# fastapi dev api_1.py
from fastapi import FastAPI

app = FastAPI(title="Work-Order API")

@app.get("/")
def health_check():
    return {"status" : "ok", "service" : "work-order-api"}

@app.get("/hello-world")
def health_check():
    return {"status" : "ok", "service" : "work-order-api", "data" : "hello-world"}