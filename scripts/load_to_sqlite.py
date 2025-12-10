import sqlite3
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = BASE_DIR / "ecommerce.db"

def create_tables(cur):
    cur.executescript(
        """
        DROP TABLE IF EXISTS payments;
        DROP TABLE IF EXISTS order_items;
        DROP TABLE IF EXISTS orders;
        DROP TABLE IF EXISTS products;
        DROP TABLE IF EXISTS customers;

        CREATE TABLE customers (
            customer_id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT,
            city TEXT,
            country TEXT
        );

        CREATE TABLE products (
            product_id INTEGER PRIMARY KEY,
            name TEXT,
            category TEXT,
            price REAL
        );

        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER,
            order_date TEXT,
            status TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        );

        CREATE TABLE order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            unit_price REAL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        );

        CREATE TABLE payments (
            payment_id INTEGER PRIMARY KEY,
            order_id INTEGER,
            payment_method TEXT,
            amount REAL,
            status TEXT,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        );
        """
    )

def load_csv(cur, table, columns, filename):
    path = DATA_DIR / filename
    with open(path, newline="", encoding="utf-8") as f:
        dr = csv.DictReader(f)
        rows = [
            tuple(row[col] for col in columns)
            for row in dr
        ]
    placeholders = ",".join("?" for _ in columns)
    cur.executemany(
        f"INSERT INTO {table} ({','.join(columns)}) VALUES ({placeholders})",
        rows
    )
    print(f"Loaded {len(rows)} rows into {table}")

def main():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    create_tables(cur)

    load_csv(cur, "customers",
             ["customer_id", "name", "email", "city", "country"],
             "customers.csv")

    load_csv(cur, "products",
             ["product_id", "name", "category", "price"],
             "products.csv")

    load_csv(cur, "orders",
             ["order_id", "customer_id", "order_date", "status"],
             "orders.csv")

    load_csv(cur, "order_items",
             ["order_item_id", "order_id", "product_id", "quantity", "unit_price"],
             "order_items.csv")

    load_csv(cur, "payments",
             ["payment_id", "order_id", "payment_method", "amount", "status"],
             "payments.csv")

    conn.commit()
    conn.close()
    print(f"Database created at {DB_PATH}")

if __name__ == "__main__":
    main()
