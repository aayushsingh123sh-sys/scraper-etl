import pandas as pd
import sqlite3

conn = sqlite3.connect('prices.db')
df = pd.read_sql("SELECT * FROM price_history", conn)
print(df)