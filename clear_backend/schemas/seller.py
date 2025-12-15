from pydantic import BaseModel
from typing import Optional


class SellerCreate(BaseModel):
    business_name: str
    contact_person: str
    email: str
    phone: str
    location: str
    description: Optional[str] = None
    certifications: Optional[str] = None
    business_license: Optional[str] = None
    organic_certificate: Optional[str] = None
    insurance_certificate: Optional[str] = None
    product_photos: Optional[str] = None
    agreement_accepted: bool = False


class SellerResponse(SellerCreate):
    id: int

    class Config:
        orm_mode = True
