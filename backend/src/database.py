from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

# Create the SQLite engine
# connect_args check_same_thread=False is needed specifically for SQLite
engine = create_engine(
    settings.database_url, 
    connect_args={"check_same_thread": False}
)

# Create the Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create the Base class for our models
Base = declarative_base()
