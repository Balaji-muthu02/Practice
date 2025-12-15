from pydantic import BaseModel
from typing import Optional


class ProductCreate(BaseModel):
    name: str
    farm_name: Optional[str] = None
    price: float
    rating: Optional[float] = None
    image_url: Optional[str] = None
    quantity: Optional[int] = 0


class ProductResponse(ProductCreate):
    id: int

    class Config:
        orm_mode = True
