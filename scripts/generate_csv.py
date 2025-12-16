import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

os.makedirs("data/raw", exist_ok=True)

# ------------------------
# Generate locations.csv
# ------------------------
locations = pd.DataFrame({
    "location_id": range(1, 6),
    "borough": ["Manhattan", "Brooklyn", "Queens", "Bronx", "Staten Island"],
    "zone": ["Zone A", "Zone B", "Zone C", "Zone D", "Zone E"],
    "service_zone": ["Yellow"] * 5
})

locations.to_csv("data/raw/locations.csv", index=False)

# ------------------------
# Generate trips.csv
# ------------------------
np.random.seed(42)
rows = 10000

start_date = datetime(2023, 1, 1)

trips = pd.DataFrame({
    "trip_id": range(1, rows + 1),
    "pickup_datetime": [start_date + timedelta(minutes=i*5) for i in range(rows)],
    "dropoff_datetime": [start_date + timedelta(minutes=i*5 + 15) for i in range(rows)],
    "trip_distance": np.random.uniform(1, 15, rows),
    "total_amount": np.random.uniform(5, 60, rows),
    "location_id": np.random.randint(1, 6, rows)
})

trips.to_csv("data/raw/trips.csv", index=False)

print("CSV files generated successfully.")
