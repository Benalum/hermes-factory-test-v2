from fastapi import FastAPI, HTTPException, Query
from typing import Optional

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/add")
def add(a: float = Query(...), b: float = Query(...)):
    return {"result": a + b}

@app.get("/subtract")
def subtract(a: float = Query(...), b: float = Query(...)):
    return {"result": a - b}

@app.get("/multiply")
def multiply(a: float = Query(...), b: float = Query(...)):
    return {"result": a * b}

@app.get("/divide")
def divide(a: float = Query(...), b: float = Query(...)):
    if b == 0:
        raise HTTPException(status_code=400, detail="Division by zero")
    return {"result": a / b}
