from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pathlib import Path
from typing import Literal

app = FastAPI()
root = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=root / "static"), name="static")

@app.get("/", response_class=FileResponse)
def read_index():
    return root / "static" / "index.html"

class CalcRequest(BaseModel):
    a: float
    b: float
    op: Literal["add", "subtract", "multiply", "divide"]

class CalcResponse(BaseModel):
    result: float
    expression: str

@app.post("/api/calc", response_model=CalcResponse)
def calculate(request: CalcRequest):
    a = request.a
    b = request.b
    op = request.op

    if op == "add":
        result = a + b
        expression = f"{a} + {b}"
    elif op == "subtract":
        result = a - b
        expression = f"{a} - {b}"
    elif op == "multiply":
        result = a * b
        expression = f"{a} × {b}"
    elif op == "divide":
        if b == 0:
            raise HTTPException(status_code=400, detail="Division by zero is not allowed.")
        result = a / b
        expression = f"{a} ÷ {b}"
    else:
        raise HTTPException(status_code=400, detail="Unsupported operation.")

    return CalcResponse(result=result, expression=expression)
