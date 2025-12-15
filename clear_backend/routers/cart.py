from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db, engine, Base
from ..models.cart import Cart
from ..schemas.cart import CartCreate, CartResponse

router = APIRouter(prefix="/cart", tags=["Cart"])


@router.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)


@router.get("/{user_id}", response_model=list[CartResponse])
def view_cart(user_id: int, db: Session = Depends(get_db)):
    items = db.query(Cart).filter(Cart.user_id == user_id).all()
    return items


@router.post("/add", response_model=CartResponse)
def add_to_cart(cart: CartCreate, db: Session = Depends(get_db)):
    existing = db.query(Cart).filter(
        Cart.user_id == cart.user_id,
        Cart.product_id == cart.product_id
    ).first()
    if existing:
        existing.quantity += cart.quantity
        db.commit()
        db.refresh(existing)
        return existing
    new_item = Cart(**cart.dict())
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item


@router.put("/update/{cart_id}", response_model=CartResponse)
def update_cart(cart_id: int, quantity: int, db: Session = Depends(get_db)):
    item = db.query(Cart).filter(Cart.id == cart_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    item.quantity = quantity
    db.commit()
    db.refresh(item)
    return item


@router.delete("/delete/{cart_id}")
def delete_cart(cart_id: int, db: Session = Depends(get_db)):
    item = db.query(Cart).filter(Cart.id == cart_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    db.delete(item)
    db.commit()
    return {"message": "Item removed from cart"}
