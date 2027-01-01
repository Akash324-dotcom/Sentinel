import sqlite3

def save_position(mmsi, lat, lon, sog, source_time, arrival_time, latency_seconds):
    conn = sqlite3.connect("sentinel.db")
    conn.execute("""
                 CREATE TABLE IF NOT EXISTS positions(
                     id INTEGER PRIMARY KEY AUTOINCREMENT, mmsi INTEGER, lat REAL, lon REAL, sog REAL, source_time TEXT, arrival_time TEXT, latency_seconds REAL, UNIQUE(mmsi, source_time))
                 """)
    conn.execute(
        "INSERT OR IGNORE INTO positions (mmsi, lat, lon, sog, source_time, arrival_time, latency_seconds) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (mmsi, lat, lon, sog, source_time, arrival_time, latency_seconds)
    )
    conn.commit()
    conn.close()