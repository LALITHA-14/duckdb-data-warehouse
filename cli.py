import duckdb
import os
import sys

con = duckdb.connect(database=":memory:")

def run_sql_file(file_path):
    with open(file_path, "r") as f:
        sql = f.read()
    queries = [q.strip() for q in sql.split(";") if q.strip()]
    for q in queries:
        try:
            result = con.execute(q).fetchall()
            for row in result:
                print(row)
        except Exception as e:
            print(f"Error in query: {q}\n{e}")

# Auto-load employees.csv if exists
if os.path.exists("employees.csv"):
    con.execute(
        "CREATE OR REPLACE TABLE employees AS SELECT * FROM read_csv_auto('employees.csv')"
    )
    print("Auto-loaded employees.csv")

# If a .sql file is passed
if len(sys.argv) > 1:
    sql_file = sys.argv[1]
    if os.path.exists(sql_file):
        run_sql_file(sql_file)
        sys.exit(0)
    else:
        print(f"SQL file not found: {sql_file}")
        sys.exit(1)

print("\nMini SQL Engine — REPL")
print("Type SQL queries or 'exit' to quit.\n")

while True:
    query = input("sql> ").strip()
    if query.lower() in ("exit", "quit"):
        break
    try:
        result = con.execute(query).fetchall()
        for row in result:
            print(row)
    except Exception as e:
        print(f"Error: {e}")
