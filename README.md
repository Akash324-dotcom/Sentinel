# Sentinel

Live AIS ship tracking with anomaly detection, built step by step.

## Why

Ships broadcast position, speed, and direction through AIS. That data arrives late and messy, so odd behaviour is found too late. Sentinel watches live ship data, saves it to SQL, flags ships behaving oddly, and measures how fresh the data is.

## Plan

1. Live data in, saved to SQL, with a latency number.
2. FastAPI backend plus a React page that polls every 30 seconds.
3. Anomaly rules: a ship goes quiet, a speed jump, a track that jumps.
4. Statistics and a forecast.
5. A guarded LLM assistant that answers only from the saved data.
6. Azure deployment, tests, README, and a demo video.

## Day 1, Dec 30, 2026

- Fetched a live ship position from the Digitraffic AIS API using Python urllib.
- Selected the freshest moving ship instead of the first record.
- Measured latency: source time to arrival time was 34 seconds.
- Saved the row to SQLite through a separate `db.py` module.
- Read rows back with a SQL query in `show_rows.py`.

Lesson from Day 1: the first record was a moored ship with 995 seconds of latency, and the first moving ship was stale at 6135 seconds. Freshest moving ship gave 34 seconds. Data selection changes the result.

## Day 2, Jan 1, 2027

- Saved many moving ships per fetch instead of one ship. Test run saved 101 fresh rows.
- Added dedupe with `UNIQUE(mmsi, source_time)` and `INSERT OR IGNORE`. Same ship, same broadcast time, duplicate row is ignored with no crash.
- Added fresh filter: latency under 300 seconds only. Stale snapshot rows with latency over 80000 seconds are skipped.
- Added speed filter: `sog` under 60 only. AIS code 102.3 means speed not available, not a real ship speed.
- Added SQL queries in `show_rows.py`: fastest 5 ships with `ORDER BY sog DESC LIMIT 5`, and average latency with `AVG(latency_seconds)`.
- Test result: fastest believable ships were 22.5, 21.7, 18.7, and 18.5 knots. Average latency was 113.1 seconds in that run.

Lesson from Day 2: live data is messy. Dedupe, freshness, and placeholder codes must be handled before statistics mean anything.

## Files

- `fetch_one.py` gets one live ship record and measures latency.
- `db.py` saves a position row into SQLite.
- `show_rows.py` reads saved rows back with SQL.

## Data source

Digitraffic, Finnish Transport Infrastructure Agency, CC BY 4.0. Coverage is Finland and the Baltic Sea.