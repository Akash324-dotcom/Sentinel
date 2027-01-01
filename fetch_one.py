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

count = 0
for ship in moving:
    props = ship["properties"]
    source_time = datetime.fromtimestamp(props["timestampExternal"] / 1000, timezone.utc)
    arrival_time = datetime.now(timezone.utc)
    latency_seconds = (arrival_time - source_time).total_seconds()
    if latency_seconds > 300:
        continue
    if props["sog"] >= 60:
        continue
    lon, lat = ship["geometry"]["coordinates"]
    save_position(
        props["mmsi"], lat, lon, props["sog"],
        source_time.isoformat(), arrival_time.isoformat(), latency_seconds
    )
    count += 1
    
print("moving ships tried to save:", count)
print("saved to sentinel.db, duplicates ignored")