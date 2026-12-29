"""
seed_data.py  -  puts practice data into MongoDB (database: restaurant_db, collection: orders)
and also saves the same data as orders_sample.csv

Run it once:   python seed_data.py
"""
import csv
import random

# ---- the "pretend restaurant world" -------------------------------------------------
RESTAURANTS = {                      # restaurant -> (city, {food: price})
    "Spice Garden":    ("Delhi",     {"Butter Chicken": 320, "Paneer Tikka": 240, "Naan": 40}),
    "Burger Hub":      ("Delhi",     {"Cheese Burger": 180, "French Fries": 90, "Cold Coffee": 110}),
    "Pizza Palace":    ("Mumbai",    {"Margherita Pizza": 350, "Garlic Bread": 120, "Pasta": 210}),
    "Tandoori Nights": ("Mumbai",    {"Chicken Tikka": 290, "Butter Naan": 50, "Dal Makhani": 200}),
    "Biryani House":   ("Hyderabad", {"Chicken Biryani": 280, "Veg Biryani": 220, "Raita": 40}),
    "Dosa Corner":     ("Bengaluru", {"Masala Dosa": 110, "Idli Sambar": 70, "Filter Coffee": 50}),
}
CUSTOMERS = ["Aman", "Riya", "Karan", "Neha", "Rahul", "Simran", "Vikas", "Pooja"]


def make_orders(total=40, seed=7):
    rng = random.Random(seed)                       # same seed = same data every time
    rows = []
    for order_id in range(1, total + 1):
        restaurant = rng.choice(list(RESTAURANTS))
        city, menu = RESTAURANTS[restaurant]
        food = rng.choice(list(menu))
        quantity = rng.randint(1, 4)
        rows.append({
            "order_id": order_id,
            "customer": rng.choice(CUSTOMERS),
            "restaurant": restaurant,
            "city": city,
            "food_item": food,
            "quantity": quantity,
            "amount": menu[food] * quantity,
            "status": "Cancelled" if rng.random() < 0.15 else "Delivered",
            "order_date": f"2026-{rng.randint(1, 3):02d}-{rng.randint(1, 28):02d}",
        })
    return rows


def save_csv(rows, path="orders_sample.csv"):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    from pymongo import MongoClient

    rows = make_orders()
    save_csv(rows)
    orders = MongoClient("mongodb://localhost:27017/")["restaurant_db"]["orders"]
    orders.delete_many({})              # start fresh
    orders.insert_many(rows)
    print("Inserted", orders.count_documents({}), "orders into restaurant_db.orders")
