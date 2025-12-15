from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db, engine, Base
from ..models.user import User
from ..schemas.user import UserCreate, UserResponse
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


@router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    u = User(name=user.name, email=user.email, password_hash=get_password_hash(user.password), phone=user.phone)
    db.add(u)
    db.commit()
    db.refresh(u)
    return u


@router.post("/login")
def login():
    # For simplicity: implement real auth later (JWT/session)
    return {"message": "Login endpoint - implement JWT/auth in production"}


@router.get("/me", response_model=UserResponse)
def me():
    # Placeholder: return current user after implementing auth
    raise HTTPException(status_code=501, detail="Not implemented - add auth to use this endpoint")


@router.post("/logout")
def logout():
    return {"message": "Logout placeholder"}
