# Synthetic E-Commerce Data Pipeline

This project generates synthetic e-commerce data, loads it into a SQLite database, and runs SQL queries across multiple tables.

## Steps

### 1. Generate Data
Run:

#### python scripts/generate_data.py
This creates 5 CSV files: customers, products, orders, order_items, payments.

### 2. Load Data into SQLite
Run:

#### python scripts/load_to_sqlite.py
This builds `ecommerce.db` and ingests all CSVs.

### 3. Run SQL Query
Run:
 
#### python scripts/run_queries.py
Executes a multi-table join query for analytics.

# Requirements
pip install faker

