import sys
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError

def test_database_connection():
    # DATABASE CONNECTION STRING FORMAT:
    # postgresql://[user]:[password]@[host]:[port]/[database_name]
    # TODO: Put your actual postgres password below!
    DATABASE_URL = "postgresql://postgres:admin@localhost:5432/postgres"
    
    engine = None
    connection = None
    
    try:
        print("Attempting to initialize SQLAlchemy engine pool...")
        engine = create_engine(DATABASE_URL)
        
        # Open an active connection slice from the pool
        connection = engine.connect()
        print("Connection successful! Python is communicating with your PostgreSQL server.")
        
        # Execute a raw SQL test query to get the server version
        query = text("SELECT version();")
        result = connection.execute(query)
        
        # Fetch and print the server version string
        server_version = result.fetchone()[0]
        print(f"\n[SERVER INFO]: {server_version}\n")
        
    except OperationalError as op_err:
        print("\n❌ DATABASE ERROR: Could not connect to PostgreSQL server.")
        print(f"Details: {op_err}")
        print("\nTroubleshooting Checklists:")
        print("1. Did you replace 'YOUR_PASSWORD_HERE' with your actual password?")
        print("2. Is the PostgreSQL Windows service running?")
        print("3. Is the port 5432 open?")
        
    except Exception as e:
        print(f"An unexpected system exception occurred: {e}")
        
    finally:
        # Prevent connection leaks by closing up shop cleanly
        if connection:
            print("Closing the active database connection context safely...")
            connection.close()
        if engine:
            print("Disposing the database engine pool...")
            engine.dispose()

if __name__ == "__main__":
    test_database_connection()