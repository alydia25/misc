import sqlite3 
import pandas as pd 
  
# Connect to SQLite database 
file = input("Database to connect to:\n") + ".db"
conn = sqlite3.connect(file) 
  
# Load CSV data into Pandas dataframe 
csv = input("File to convert:\n") + ".csv"
df = pd.read_csv(csv, skiprows=1) 
# Write the data to a SQLite table
for column in df.columns:
    column_df = df[[column]]
    column_df.columns=[f'{column}_data']
    column_df.to_sql(f'{column}_table', conn, if_exists='replace', index=False)
    
conn.close() 
print("csv successfully converted to sqlite database")
