import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "ecommerce.db"

def main():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    query = """
    SELECT
        c.customer_id,
        c.name AS customer_name,
        p.category,
        SUM(oi.quantity * oi.unit_price) AS total_spent
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    WHERE o.status != 'CANCELLED'
    GROUP BY c.customer_id, p.category
    ORDER BY total_spent DESC
    LIMIT 20;
    """

    for row in cur.execute(query):
        print(row)

    conn.close()

if __name__ == "__main__":
    main()
