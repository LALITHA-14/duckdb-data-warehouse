import duckdb
import os

print("Starting ETL process...")

# Connect to DuckDB (creates warehouse.duckdb)
con = duckdb.connect("warehouse.duckdb")

# ----------------------------
# INGEST CSV FILES
# ----------------------------
con.execute("""
CREATE OR REPLACE TABLE raw_trips AS
SELECT *
FROM read_csv_auto('data/raw/trips.csv');
""")

con.execute("""
CREATE OR REPLACE TABLE raw_locations AS
SELECT *
FROM read_csv_auto('data/raw/locations.csv');
""")

print("Raw data loaded.")

# ----------------------------
# DIMENSION: LOCATION
# ----------------------------
con.execute("""
CREATE OR REPLACE TABLE dim_location AS
SELECT
    location_id::INTEGER AS location_id,
    borough,
    zone,
    service_zone
FROM raw_locations;
""")

# ----------------------------
# DIMENSION: DATE
# ----------------------------
con.execute("""
CREATE OR REPLACE TABLE dim_date AS
SELECT DISTINCT
    CAST(strftime(pickup_datetime, '%Y%m%d') AS INTEGER) AS date_id,
    DATE(pickup_datetime) AS date,
    year(pickup_datetime) AS year,
    month(pickup_datetime) AS month,
    day(pickup_datetime) AS day,
    strftime(pickup_datetime, '%A') AS weekday
FROM raw_trips;
""")

print("Dimension tables created.")

# ----------------------------
# FACT TABLE
# ----------------------------
con.execute("""
CREATE OR REPLACE TABLE fact_trips AS
SELECT
    trip_id::INTEGER            AS trip_id,
    pickup_datetime::TIMESTAMP  AS pickup_datetime,
    dropoff_datetime::TIMESTAMP AS dropoff_datetime,
    trip_distance::DOUBLE       AS trip_distance,
    total_amount::DOUBLE        AS total_amount,
    CAST(strftime(pickup_datetime, '%Y%m%d') AS INTEGER) AS date_id,
    location_id::INTEGER        AS location_id
FROM raw_trips;

""")

print("Fact table created.")

# ----------------------------
# EXPORT TO PARQUET
# ----------------------------
os.makedirs("output", exist_ok=True)

con.execute("COPY fact_trips TO 'output/fact_trips.parquet' (FORMAT PARQUET);")
con.execute("COPY dim_date TO 'output/dim_date.parquet' (FORMAT PARQUET);")
con.execute("COPY dim_location TO 'output/dim_location.parquet' (FORMAT PARQUET);")

print("Parquet files generated successfully.")
