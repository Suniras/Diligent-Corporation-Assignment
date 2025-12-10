import csv
import random
from datetime import datetime, timedelta
from faker import Faker
from pathlib import Path

fake = Faker()
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

NUM_CUSTOMERS = 50
NUM_PRODUCTS = 20
NUM_ORDERS = 100

def generate_customers():
    customers = []
    for cid in range(1, NUM_CUSTOMERS + 1):
        customers.append({
            "customer_id": cid,
            "name": fake.name(),
            "email": fake.email(),
            "city": fake.city(),
            "country": fake.country()
        })
    return customers

def generate_products():
    products = []
    for pid in range(1, NUM_PRODUCTS + 1):
        products.append({
            "product_id": pid,
            "name": f"Product {pid}",
            "category": random.choice(["Electronics", "Clothing", "Books", "Home", "Toys"]),
            "price": round(random.uniform(5, 500), 2)
        })
    return products

def generate_orders(customers):
    orders = []
    start_date = datetime.now() - timedelta(days=180)
    for oid in range(1, NUM_ORDERS + 1):
        customer = random.choice(customers)
        order_date = start_date + timedelta(days=random.randint(0, 180))
        orders.append({
            "order_id": oid,
            "customer_id": customer["customer_id"],
            "order_date": order_date.strftime("%Y-%m-%d"),
            "status": random.choice(["PLACED", "SHIPPED", "DELIVERED", "CANCELLED"])
        })
    return orders

def generate_order_items(orders, products):
    order_items = []
    item_id = 1
    for order in orders:
        for _ in range(random.randint(1, 5)):
            product = random.choice(products)
            quantity = random.randint(1, 3)
            order_items.append({
                "order_item_id": item_id,
                "order_id": order["order_id"],
                "product_id": product["product_id"],
                "quantity": quantity,
                "unit_price": product["price"]
            })
            item_id += 1
    return order_items

def generate_payments(orders):
    payments = []
    payment_id = 1
    for order in orders:
        if order["status"] == "CANCELLED":
            status = "REFUNDED"
            amount = 0
        else:
            status = "PAID"
            amount = 0  # we’ll derive from items later, can stay 0 for demo

        payments.append({
            "payment_id": payment_id,
            "order_id": order["order_id"],
            "payment_method": random.choice(["CARD", "UPI", "NETBANKING", "COD"]),
            "amount": amount,
            "status": status
        })
        payment_id += 1
    return payments

def write_csv(filename, fieldnames, rows):
    path = DATA_DIR / filename
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {path}")

def main():
    customers = generate_customers()
    products = generate_products()
    orders = generate_orders(customers)
    order_items = generate_order_items(orders, products)
    payments = generate_payments(orders)

    write_csv("customers.csv",
              ["customer_id", "name", "email", "city", "country"],
              customers)
    write_csv("products.csv",
              ["product_id", "name", "category", "price"],
              products)
    write_csv("orders.csv",
              ["order_id", "customer_id", "order_date", "status"],
              orders)
    write_csv("order_items.csv",
              ["order_item_id", "order_id", "product_id", "quantity", "unit_price"],
              order_items)
    write_csv("payments.csv",
              ["payment_id", "order_id", "payment_method", "amount", "status"],
              payments)

if __name__ == "__main__":
    main()
