from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import SessionLocal

app = FastAPI()


# Database dependency
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# Test database session
@app.get("/test-db")
def test_database(db: Session = Depends(get_db)):

    return {
        "message": "Database session created successfully"
    }