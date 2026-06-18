import datetime
import time
import random
from sqlalchemy import create_engine, text, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.exc import OperationalError

# 1. Initialize the ORM Base Class
Base = declarative_base()
<<<<<<< HEAD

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
DATABASE_URL = "postgresql://postgres:admin@localhost:5432/postgres"

def extract_live_market_data():
    """
    Simulates extracting streaming market data from an external financial API.
    Returns a dictionary matching our structural schema profiles.
    """
    # A pool of target market assets
    market_pool = [
        {"scrip": "AAPL", "company": "Apple Inc."},
        {"scrip": "TSLA", "company": "Tesla Motors"},
        {"scrip": "NVDA", "company": "NVIDIA Corporation"},
        {"scrip": "MSFT", "company": "Microsoft Corp."}
    ]
    
    # Pick one asset at random to simulate an incoming stream packet
    selected_asset = random.choice(market_pool)
    
    # Generate a realistic volatile market price (between $100.00 and $900.00)
    simulated_price = round(random.uniform(100.0, 900.0), 2)
    
    # Construct and return the structured data payload
    return {
        "scrip": selected_asset["scrip"],
        "company": selected_asset["company"],
        "current_price": simulated_price
    }

def run_data_pipeline():
    print("Initializing Database Engine Context...")
    engine = create_engine(DATABASE_URL)
    
    # Automatically build the table in PostgreSQL based on our class definition above!
    print("Syncing structural schemas with PostgreSQL...")
    Base.metadata.create_all(engine)
    
    # Create a factory for managing isolated database transactions
    Session = sessionmaker(bind=engine)
    session = Session()
    
    print("\n🚀 Streaming Pipeline Activated. Press CTRL+C to terminate pipeline execution.\n")
    
    try:
        while True:
            # Step 1: Extract data package
            data_packet = extract_live_market_data()
            
            # Step 2: Map the raw packet data directly into our ORM Data Object
            new_record = StockPrice(
                scrip=data_packet["scrip"],
                company=data_packet["company"],
                current_price=data_packet["current_price"]
            )
            
            # Step 3: Stage and Commit the record into PostgreSQL
            session.add(new_record)
            session.commit()
            
            print(f"📥 [INGESTED]: {data_packet['scrip']} | ${data_packet['current_price']} | At: {datetime.datetime.now()}")
            
            # Cool down for 3 seconds before requesting the next data packet
            time.sleep(3)
            
    except KeyboardInterrupt:
        print("\nPipeline shutdown signal received via terminal command.")
    except Exception as e:
        print(f"\nA critical runtime error occurred: {e}")
    finally:
        print("Safely terminating active session contexts...")
        session.close()
        engine.dispose()
        print("Pipeline shut down gracefully.")

if __name__ == "__main__":
    run_data_pipeline()
