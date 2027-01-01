import sqlite3

conn = sqlite3.connect("sentinel.db")

rows = conn.execute(
    "SELECT mmsi, lat, lon, sog, latency_seconds FROM positions"
).fetchall()

for row in rows:
    print(row)
    
print("Total rows: ", len(rows))

f_ships = conn.execute(
    "SELECT mmsi, lat, lon, sog, latency_seconds FROM positions ORDER BY sog DESC LIMIT 5"
).fetchall()
avg_lat = conn.execute(
    "SELECT AVG(latency_seconds) FROM positions"
).fetchone()[0]
conn.close()

print("Fastest 5 ships: ")
for ship in f_ships:
    print(ship)
    
print("Average latency: ", avg_lat)