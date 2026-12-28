from database import SessionLocal
from sqlalchemy.orm import Session

def get_db():
    db = SessionLocal()

    try:
        # Provides DB session to the FastAPI endpoint
        yield db

    finally:
        db.close()