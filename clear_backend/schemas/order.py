from pydantic import BaseModel
from typing import Optional


class OrderCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int
    total_price: float


class OrderResponse(OrderCreate):
    id: int
    status: Optional[str]

    class Config:
        orm_mode = True
