from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db, engine, Base
from ..models.contact import ContactMessage
from ..schemas.contact import ContactCreate, ContactResponse

router = APIRouter(prefix="/contact", tags=["Contact"])


@router.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)


@router.post("/", response_model=ContactResponse)
def submit_contact(msg: ContactCreate, db: Session = Depends(get_db)):
    m = ContactMessage(**msg.dict())
    db.add(m)
    db.commit()
    db.refresh(m)
    return m


@router.get("/all", response_model=list[ContactResponse])
def list_messages(db: Session = Depends(get_db)):
    return db.query(ContactMessage).all()
