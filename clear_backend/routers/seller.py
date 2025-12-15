from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db, engine, Base
from ..models.seller import Seller
from ..schemas.seller import SellerCreate, SellerResponse

router = APIRouter(prefix="/seller", tags=["Seller"])


@router.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)


@router.post("/apply", response_model=SellerResponse)
def apply_seller(seller: SellerCreate, db: Session = Depends(get_db)):
    s = Seller(**seller.dict())
    db.add(s)
    db.commit()
    db.refresh(s)
    return s


@router.get("/all", response_model=list[SellerResponse])
def get_all_sellers(db: Session = Depends(get_db)):
    return db.query(Seller).all()


@router.get("/{seller_id}", response_model=SellerResponse)
def get_seller(seller_id: int, db: Session = Depends(get_db)):
    s = db.query(Seller).filter(Seller.id == seller_id).first()
    if not s:
        raise HTTPException(status_code=404, detail="Seller not found")
    return s


@router.put("/update/{seller_id}", response_model=SellerResponse)
def update_seller(seller_id: int, seller: SellerCreate, db: Session = Depends(get_db)):
    existing = db.query(Seller).filter(Seller.id == seller_id).first()
    if not existing:
        raise HTTPException(status_code=404, detail="Seller not found")
    for k, v in seller.dict().items():
        setattr(existing, k, v)
    db.commit()
    db.refresh(existing)
    return existing


@router.delete("/delete/{seller_id}")
def delete_seller(seller_id: int, db: Session = Depends(get_db)):
    s = db.query(Seller).filter(Seller.id == seller_id).first()
    if not s:
        raise HTTPException(status_code=404, detail="Seller not found")
    db.delete(s)
    db.commit()
    return {"message": "Seller deleted"}
