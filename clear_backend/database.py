from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from typing import Generator

# EDIT THIS: put your Postgres connection URL (keep DB name blank if you will fill it later)
DATABASE_URL = "postgresql://USERNAME:PASSWORD@localhost:5432/DB_NAME"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db() -> Generator:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
