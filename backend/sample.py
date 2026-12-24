
from fastapi import FastAPI

# Initialize FastAPI application
app = FastAPI()

# Root endpoint
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI ToDo Application!"}

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}
