import duckdb
import time

con = duckdb.connect("warehouse.duckdb")

def run_query(query):
    start = time.time()
    con.execute(query).fetchall()
    end = time.time()
    return round(end - start, 6)

# -----------------------------
# CSV QUERY
# -----------------------------
csv_query = """
SELECT AVG(total_amount)
FROM read_csv_auto('data/raw/trips.csv');
"""

# -----------------------------
# PARQUET QUERY (FIXED)
# -----------------------------
parquet_query = """
SELECT AVG(total_amount)
FROM read_parquet('output/fact_trips.parquet');
"""

csv_time = run_query(csv_query)
parquet_time = run_query(parquet_query)

print("Benchmark Results")
print("-----------------")
print(f"CSV Query Time     : {csv_time} seconds")
print(f"Parquet Query Time : {parquet_time} seconds")
