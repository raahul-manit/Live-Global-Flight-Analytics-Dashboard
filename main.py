import requests
import pandas as pd
from datetime import datetime
import os

# API URL
url = "https://opensky-network.org/api/states/all"

# Get data from API
response = requests.get(url, timeout=60)
data = response.json()

# Column names based on OpenSky state vector format
columns = [
    "icao24",
    "callsign",
    "origin_country",
    "time_position",
    "last_contact",
    "longitude",
    "latitude",
    "baro_altitude",
    "on_ground",
    "velocity",
    "true_track",
    "vertical_rate",
    "sensors",
    "geo_altitude",
    "squawk",
    "spi",
    "position_source"
]

# Convert API data to DataFrame
df = pd.DataFrame(data["states"], columns=columns)

# Add fetch time
df["fetch_time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Make sure raw folder exists
os.makedirs("data/raw", exist_ok=True)

# File name with timestamp
file_name = f"data/raw/flights_raw_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

# Save CSV
df.to_csv(file_name, index=False)

print("Raw flight data saved successfully.")
print("Rows:", len(df))
print("File:", file_name)