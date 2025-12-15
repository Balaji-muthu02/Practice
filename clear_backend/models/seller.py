from sqlalchemy import Column, Integer, String, Boolean, Text
from ..database import Base


class Seller(Base):
    __tablename__ = "sellers"

    id = Column(Integer, primary_key=True, index=True)
    business_name = Column(String, nullable=False)
    contact_person = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    location = Column(String, nullable=False)
    description = Column(Text)
    certifications = Column(Text)
    business_license = Column(String)
    organic_certificate = Column(String)
    insurance_certificate = Column(String)
    product_photos = Column(Text)
    agreement_accepted = Column(Boolean, default=False)
