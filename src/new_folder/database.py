from sqlalchemy.orm import sessionmaker,Session, DeclarativeBase
from sqlalchemy import create_engine
from fastapi import Depends
from typing import Annotated
import os

from dotenv import load_dotenv
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL environment variable is not set")
engine=create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
class Base(DeclarativeBase):
    pass
def get_session():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

SessionDep=Annotated[Session, Depends(get_session)]