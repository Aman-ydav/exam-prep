"""Syllabus extras: BSON types, a simple prediction from MongoDB data, and a tiny machine-learning model."""
from datetime import datetime

import numpy as np
from bson import Decimal128, ObjectId


# ---------- BSON types in practice (Unit II practical: "use and explore BSON data types") ----------
def bson_demo(db):
    types = db["type_demo"]
    types.delete_many({})
    types.insert_one({
        "name": "Aman",                          # string
        "visits": 3,                             # int
        "rating": 4.5,                           # double
        "price": Decimal128("99.90"),            # exact decimal (money)
        "vip": True,                             # boolean
        "joined": datetime(2026, 1, 5),          # date
        "tags": ["spicy", "veg"],                # array
        "address": {"city": "Delhi"},            # embedded document
        "note": None,                            # null
    })
    doc = types.find_one({}, {"_id": 0})
    return {k: type(v).__name__ for k, v in doc.items()}, types.count_documents({"joined": {"$gt": datetime(2026, 1, 1)}})


# ---------- predictive analytics: data from MongoDB -> a prediction ----------
def monthly_sales(orders):
    pipeline = [
        {"$match": {"status": "Delivered"}},
        {"$group": {"_id": {"$substr": ["$order_date", 0, 7]}, "sales": {"$sum": "$amount"}}},
        {"$sort": {"_id": 1}},
    ]
    return list(orders.aggregate(pipeline))


def predict_next_month(sales):
    x = np.arange(len(sales))                      # 0, 1, 2 ...  (month numbers)
    y = [m["sales"] for m in sales]
    slope, start = np.polyfit(x, y, 1)             # the straight line that fits best
    return round(slope * len(sales) + start)       # where the line goes next


def save_prediction(db, value):
    db["predictions"].insert_one({"for": "next month", "sales": value, "made_by": "straight-line trend"})


# ---------- a first machine-learning model (needs: pip install scikit-learn) ----------
def cancel_model(orders):
    from sklearn.linear_model import LogisticRegression
    rows = list(orders.find({}, {"_id": 0, "amount": 1, "quantity": 1, "status": 1}))
    X = [[r["amount"], r["quantity"]] for r in rows]                 # what we know about an order
    y = [1 if r["status"] == "Cancelled" else 0 for r in rows]       # what we want to guess
    model = LogisticRegression(max_iter=1000).fit(X, y)
    accuracy = model.score(X, y)
    always_delivered = 1 - sum(y) / len(y)                           # the lazy guess "nothing is ever cancelled"
    chance = model.predict_proba([[1400, 4]])[0][1]                  # chance a Rs 1400, 4-plate order is cancelled
    return round(accuracy, 3), round(always_delivered, 3), round(float(chance), 3)
