import requests
from bs4 import BeautifulSoup
import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime
import time # New: To pause between requests

# 1. SCALABILITY: We use a list [] to store multiple targets
urls = [
    "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html",
    "http://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html",
    "http://books.toscrape.com/catalogue/soumission_998/index.html",
    "http://books.toscrape.com/catalogue/sharp-objects_997/index.html",
    "http://books.toscrape.com/catalogue/sapiens-a-brief-history-of-humankind_996/index.html"
]

def extract_price(url):
    """ Now takes a specific 'url' as an argument """
    try:
        # We need a fake "User-Agent" so websites don't block us (looks like a real Chrome browser)
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            price_text = soup.find('p', class_='price_color').text
            title_text = soup.find('h1').text
            return title_text, price_text
    except Exception as e:
        print(f"Error fetching {url}: {e}")
    return None, None

def transform_data(title, price_text):
    clean_price = float(price_text.replace('£', ''))
    now = datetime.now()
    
    data = {
        'product_name': title,
        'price': clean_price,
        'date_checked': now
    }
    print(f"💰 Found: {title} | Price: ${clean_price}")
    return pd.DataFrame([data])

def load_data(df):
    engine = create_engine('sqlite:///prices.db')
    df.to_sql('price_history', engine, if_exists='append', index=False)

if __name__ == "__main__":
    print(f"Starting job. Tracking {len(urls)} items...\n")
    
    # 2. THE LOOP: This runs the same logic for every link in our list
    for link in urls:
        name, raw_price = extract_price(link)
        
        if name and raw_price:
            clean_df = transform_data(name, raw_price)
            load_data(clean_df)
        
        # 3. POLITENESS: Sleep for 1 second so we don't crash the server
        time.sleep(1)
        
    print("\nJob complete!")