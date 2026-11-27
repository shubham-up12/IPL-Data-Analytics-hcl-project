import sqlite3
import pandas as pd

conn = sqlite3.connect("ipl.db")

matches = pd.read_csv("dataset/matches.csv")
deliveries = pd.read_csv("dataset/deliveries.csv")

matches.to_sql("matches", conn, if_exists="replace", index=False)
deliveries.to_sql("deliveries", conn, if_exists="replace", index=False)

print("IPL Data Imported Successfully!")

conn.close()