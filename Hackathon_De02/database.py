from fastapi import Depends
from sqlalchemy.orm import Session, sessionmaker, declarative_base
from sqlalchemy import create_engine
from typing import Annotated 

URL = "mysql+pymysql://root:12345678@127.0.0.1/course_db"

engine = create_engine(URL)

Base = declarative_base()

SessionLocal = sessionmaker(autoflush=False, autocommit = False, bind= engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


data_base = Annotated[Session, Depends(get_db)]
