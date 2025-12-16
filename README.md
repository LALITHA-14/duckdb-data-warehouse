\# 🧠 DuckDB Mini SQL Engine \& Data Warehouse



A \*\*placement-ready, end-to-end data engineering task\*\* that demonstrates how a lightweight SQL engine, ETL pipeline, and analytical benchmarking can be built using \*\*Python + DuckDB\*\*.



This project covers:



\* CSV ingestion

\* In-memory SQL execution (REPL \& batch mode)

\* ETL → Fact \& Dimension modeling

\* Parquet-based analytics

\* Performance benchmarking (CSV vs Parquet)



---



\## 🚀 Key Features



\* Interactive \*\*SQL REPL\*\* (like a mini database shell)

\* Batch execution of `.sql` files

\* Auto-loading of CSV datasets

\* ETL pipeline creating dimension \& fact tables

\* Parquet file generation

\* Performance comparison: CSV vs Parquet

\* Real SQL behavior (GROUP BY, aggregation rules, binder errors)



---



\## 🧱 Project Structure



```

duckdb-data-warehouse/

├── README.md

├── cli.py

├── data

│   └── raw

│       ├── locations.csv

│       └── trips.csv

├── employees.csv

├── output

│   ├── dim\_date.parquet

│   ├── dim\_location.parquet

│   └── fact\_trips.parquet

├── queries.sql

├── requirements.txt

├── run\_all.bat

├── screenshots

│   ├── batch\_sql\_execution.png

│   ├── benchmark\_results.png

│   ├── etl\_execution.png

│   └── interactive\_sql\_repl.png

├── scripts

│   ├── benchmark.py

│   ├── etl.py

│   └── generate\_csv.py

└── warehouse.duckdb


```



---



\## ⚙️ Setup Instructions



\### 1️⃣ Clone the Repository



```bash

git clone <your-github-repo-url>

cd duckdb-data-warehouse

```



\### 2️⃣ Create \& Activate Virtual Environment



```bash

python -m venv venv

venv\\\\Scripts\\\\activate

```



\### 3️⃣ Install Dependencies



```bash

pip install -r requirements.txt

```



---



\## ▶️ How to Run the Project



\### 🔹 Step 1: Run ETL Pipeline



```bash

python scripts/etl.py

```



Expected output:



```

Starting ETL process...

Raw data loaded.

Dimension tables created.

Fact table created.

Parquet files generated successfully.

```



---



\### 🔹 Step 2: Run Performance Benchmark



```bash

python scripts/benchmark.py

```



Sample output:



```

Benchmark Results

-----------------

CSV Query Time     : 0.055109 seconds

Parquet Query Time : 0.026059 seconds

```



📌 \*\*Observation:\*\* Parquet queries are ~2× faster than CSV.



---



\### 🔹 Step 3: Run SQL Engine (Batch Mode)



```bash

python cli.py queries.sql

```



This will:



\* Auto-load `employees.csv`

\* Execute all SQL queries from `queries.sql`

\* Print results to the console



---



\### 🔹 Step 4: Run SQL Engine (Interactive REPL)



```bash

python cli.py

```



Then inside the prompt:



```sql

SELECT \\\* FROM employees;

SELECT department, COUNT(\\\*) FROM employees GROUP BY department;

exit

```



---



\## 📊 Benchmark Results



| Storage Format | Query Time (seconds) |

| -------------- | -------------------- |

| CSV            | ~0.055               |

| Parquet        | ~0.026               |



✔ Demonstrates columnar storage efficiency

✔ Reduced I/O and faster analytical queries



---



Screenshots folder:



```

/screenshots

```



---



\## 🧠 Concepts Demonstrated



\* ETL pipeline design

\* Star schema (Fact \& Dimension tables)

\* SQL parsing \& execution

\* Aggregations \& GROUP BY semantics

\* In-memory analytics

\* Columnar storage (Parquet)

\* Performance benchmarking



---



\## 🛠️ Tech Stack



\* \*\*Python 3.10+\*\*

\* \*\*DuckDB\*\* (Analytical SQL engine)

\* \*\*Pandas\*\* (Data processing)

\* \*\*Parquet\*\* (Columnar storage)

\* \*\*CSV\*\* (Raw data source)



---



\## 🎯 Resume Description 

> Built a mini SQL engine and analytical data warehouse using Python and DuckDB. Implemented CSV ingestion, interactive SQL REPL, batch query execution, ETL pipelines with fact/dimension modeling, Parquet-based analytics, and performance benchmarking comparing CSV vs Parquet.



---





