import requests
import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime

# Initialize our SQL database connection
engine = create_engine('sqlite:///nepal_market.db')

# Our targeted ticker list
stock_list = ['NABIL', 'NTC', 'NICA', 'HIDCL']

print("Starting the automated market extraction loop...")

# Everything indented under this 'for' line happens to EACH stock one by one
for symbol in stock_list:
    print(f"-> Fetching live data for: {symbol}")
    
    # 1. EXTRACT
    url = f"https://nepsetty.kokomo.workers.dev/api?symbol={symbol}"
    response = requests.get(url)
    data = response.json()  # This is a raw Python dictionary
    
    # 2. TRANSFORM (Done immediately inside the loop for each stock)
    raw_df = pd.DataFrame([data])
    
    cleaned_df = pd.DataFrame()
    cleaned_df['scrip'] = raw_df['symbol']
    cleaned_df['company'] = raw_df['company_name']
    cleaned_df['current_price'] = raw_df['ltp']
    cleaned_df['last_updated'] = raw_df['last_updated']
    cleaned_df['extracted_at'] = datetime.now()
    
    # 3. LOAD (Append each row directly to SQL before moving to the next stock)
    # We use if_exists='append' so they stack on top of each other!
    cleaned_df.to_sql('stock_prices', con=engine, if_exists='append', index=False)

print("\nSuccess! All stocks processed and securely saved into nepal_market.db.")