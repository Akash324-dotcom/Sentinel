import sqlite3

def save_position(mmsi, lat, lon, sog, source_time, arrival_time, latency_seconds):
    conn = sqlite3.connect("sentinel.db")
    conn.execute("""
                 CREATE TABLE IF NOT EXISTS positions(
                     mmsi INTEGER, lat REAL, lon REAL, sog REAL, source_time TEXT, arrival_time TEXT, latency_seconds REAL)
                 """)
    conn.execute(
        "INSERT INTO positions VALUES (?, ?, ?, ?, ?, ?, ?)",
        (mmsi, lat, lon, sog, source_time, arrival_time, latency_seconds),
    )
    conn.commit()
    conn.close()