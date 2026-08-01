from fastapi import FastAPI
from pydantic import BaseModel
from typing import Literal

app = FastAPI()


class ProrationRequest(BaseModel):
    old_price: float
    new_price: float
    days_remaining: float
    days_in_actual_month: float
    spec: Literal["v1", "v2"]


class ProrationResponse(BaseModel):
    charge: float


@app.get("/")
def health_check():
    return {"status": "Proration endpoint is running."}


@app.post("/prorate", response_model=ProrationResponse)
def prorate(req: ProrationRequest):
    price_difference = req.new_price - req.old_price

    # This is the whole "business rule": pick the right divisor
    divisor = 30 if req.spec == "v1" else req.days_in_actual_month

    charge = price_difference * (req.days_remaining / divisor)

    return {"charge": charge}
