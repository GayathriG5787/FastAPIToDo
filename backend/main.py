from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text, select

from database import Base, engine
from dependencies import get_db
from models import Task
from schemas import TaskResponse

# Create database tables
# Base.metadata.create_all(bind=engine)

# Initialize FastAPI application
app = FastAPI()

# Root endpoint
# Route decorator
@app.get('/')
def home():
    return {"message": "Welcome to FastAPI ToDo Application"}

# Health check endpoint
@app.get('/health')
def health_check():
    return {"status": "Healthy"}

@app.get("/db-test")
def database_test():
    # Opens db connection and automatically releases it when the block finish
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return {
            "database": "connected",
            # scalar() extracts the first value from each row of a DB query result
            # SELECT 1 returns 1 without accessing any DB table. 
            "result": result.scalar()
        }

# db: Session => Python type annotation
@app.get("/db-session-test", response_model=list[TaskResponse])
def get_tasks(db: Session = Depends(get_db)):
    statement = select(Task)
    tasks = db.scalars(statement).all()
    return tasks