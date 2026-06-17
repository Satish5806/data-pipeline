import datetime
import time
import random
from sqlalchemy import create_engine, text, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.exc import OperationalError

# 1. Initialize the ORM Base Class
Base = declarative_base()

# 2. Define the Target Database Table Schema
class StockPrice(Base):
    __tablename__ = "stock_prices"
    
    # Define columns with strict data types
    id = Column(Integer, primary_key=True, autoincrement=True)
    scrip = Column(String(10), nullable=False)
    company = Column(String(100), nullable=False)
    current_price = Column(Float, nullable=False)
    extracted_at = Column(DateTime, default=datetime.datetime.utcnow)

# Database credentials configuration
DATABASE_URL = "postgresql://postgres:YOUR_PASSWORD_HERE@localhost:5432/postgres"