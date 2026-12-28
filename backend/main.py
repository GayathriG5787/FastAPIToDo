from fastapi import FastAPI
from sqlalchemy import text 

from database import Base, engine
import models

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
            # scalar() returns the first column of first row.
            # SELECT 1 returns 1 row and 1 column. 
            "result": result.scalar()
        }