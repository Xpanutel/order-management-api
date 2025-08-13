from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from .models import StatusEnum

class OrderCreate(BaseModel):
    client: str
    items: str
    amount: float

class OrderUpdateStatus(BaseModel):
    status: StatusEnum

class OrderOut(BaseModel):
    id: int
    client: str
    items: str
    amount: float
    status: StatusEnum
    created_at: datetime

    class Config:
        orm_mode = True
