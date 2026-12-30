import sqlite3

conn = sqlite3.connect("sentinel.db")

rows = conn.execute(
    "SELECT mmsi, lat, lon, sog, latency_seconds FROM positions"
).fetchall()
conn.close()

for row in rows:
    print(row)
    
print("Total rows: ", len(rows))