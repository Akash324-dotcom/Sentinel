import gzip
import json
import urllib.request
from datetime import datetime, timezone
from db import save_position

url = "https://meri.digitraffic.fi/api/ais/v1/locations"
request = urllib.request.Request(url, headers={
    "Digitraffic-User": "AkashMaity/Sentinel",
    "Accept-Encoding": "gzip",
})

with urllib.request.urlopen(request) as response:
    raw = response.read()
    if response.headers.get("Content-Encoding") == "gzip":
        raw = gzip.decompress(raw)
        
data = json.loads(raw)

moving = [
    ship for ship in data["features"]
    if ship["properties"]["sog"] > 1
]

first = max(
    moving, key=lambda ship: ship["properties"]["timestampExternal"]
)

print("arrival time UTC:", datetime.now(timezone.utc).isoformat())
print(json.dumps(first, indent=2))

props = first["properties"]
source_time = datetime.fromtimestamp(props["timestampExternal"] / 1000, timezone.utc)
arrival_time = datetime.now(timezone.utc)
latency_seconds = (arrival_time - source_time).total_seconds()

print("source time UTC:", source_time.isoformat())
print("arrival time UTC:", arrival_time.isoformat())
print("latency seconds:", latency_seconds)

lon, lat = first["geometry"]["coordinates"]
save_position(
    props["mmsi"], lat, lon, props["sog"],
    source_time.isoformat(), arrival_time.isoformat(), latency_seconds
)
print("saved to sentinel.db")