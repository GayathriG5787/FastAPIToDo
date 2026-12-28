import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Load Env variables
load_dotenv()

# Database configuration
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password= os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"), 
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME")
)

# Create Database Engine
engine = create_engine(DATABASE_URL)

# Create Session Factory
# Session factory => object that produces DB session whenever requested
# A flush sends pending changes from the SQLAlchemy session to the database within the current transaction. 
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# Base class for database models
class Base(DeclarativeBase):
    pass