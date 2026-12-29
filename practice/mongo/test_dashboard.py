"""Self-check: runs restaurant_dashboard.py against a pretend MongoDB (mongomock) and checks every answer.
You do NOT need this for the exam. It only proves the notebook code is correct."""
import os
os.environ["MPLBACKEND"] = "Agg"

import mongomock
import pymongo
pymongo.MongoClient = mongomock.MongoClient            # swap the real MongoDB for a pretend one

import seed_data
rows = seed_data.make_orders()
fake = mongomock.MongoClient()
fake["restaurant_db"]["orders"].insert_many([dict(r) for r in rows])

# make the notebook's MongoClient(...) return the SAME pretend server
mongomock.MongoClient = lambda *a, **k: fake
pymongo.MongoClient = mongomock.MongoClient

ns = {}
exec(compile(open("restaurant_dashboard.py", encoding="utf-8").read(), "restaurant_dashboard.py", "exec"), ns)

# ---- expected answers, worked out with plain Python (no MongoDB) ----
ok = [r for r in rows if r["status"] != "Cancelled"]
rev = {}
for r in ok:
    rev[r["restaurant"]] = rev.get(r["restaurant"], 0) + r["amount"]
top3 = sorted(rev.items(), key=lambda kv: -kv[1])[:3]

t1 = ns["top_restaurants"]()
assert list(zip(t1["restaurant"], t1["revenue"])) == top3, "Task 1 wrong"

ns["apply_filter"](300)
assert len(ns["filtered_df"]) == len([r for r in rows if r["amount"] >= 300]), "Task 2 wrong"

qty = {}
for r in rows:
    qty[r["food_item"]] = qty.get(r["food_item"], 0) + r["quantity"]
best_food = max(qty, key=qty.get)
assert ns["most_popular_food"]()["_id"] == best_food, "Task 3 wrong"

pct = sum(r["status"] == "Cancelled" for r in rows) / len(rows) * 100
assert abs(ns["cancelled_percentage"]() - pct) < 1e-9, "Task 4 wrong"

city = {}
for r in ok:
    city[r["city"]] = city.get(r["city"], 0) + r["amount"]
c = ns["city_sales"]()
assert dict(zip(c["city"], c["sales"])) == city, "Task 5 wrong"
ns["draw_city_chart"]()

ns["show_history"]("Aman")                       # should just display a table
ns["export_csv"](None)                           # Task 7 - saves the filtered orders
assert os.path.exists("filtered_orders.csv"), "Task 7 wrong"
os.remove("filtered_orders.csv")

ns["f_customer"].value, ns["f_food"].value, ns["f_amount"].value = "Test User", "Test Dish", 250
before = fake["restaurant_db"]["orders"].count_documents({})
ns["add_order"](None)                            # Task 8
assert fake["restaurant_db"]["orders"].count_documents({}) == before + 1, "Task 8 wrong"
new = fake["restaurant_db"]["orders"].find_one({"customer": "Test User"})
assert new["order_id"] == 41 and new["city"], "Task 8 new document wrong"

print("ALL 8 TASKS PASSED")
print("Top 3:", top3, "| popular:", best_food, "| cancelled %:", round(pct, 1), "| cities:", city)

# ---------------- variations + the short paper version ----------------
import variations as v
col = fake["restaurant_db"]["orders"]
base = [dict(r) for r in rows]
delivered = [r for r in base if r["status"] == "Delivered"]
assert v.revenue_in_city(col, "Delhi") == sum(r["amount"] for r in delivered if r["city"] == "Delhi")
avg = {r["_id"]: r["avg_amount"] for r in v.average_order_value(col)}
for c in set(r["customer"] for r in delivered):
    mine = [r["amount"] for r in delivered if r["customer"] == c]
    assert abs(avg[c] - sum(mine) / len(mine)) < 1e-9
months = {r["_id"]: r["orders"] for r in v.orders_per_month(col)}
assert sum(months.values()) == col.count_documents({}) and all(len(k) == 7 for k in months)
rate = v.cancel_rate_per_restaurant(col)
assert rate["Spice Garden"] == round(sum(1 for r in base if r["restaurant"] == "Spice Garden" and r["status"] == "Cancelled") / sum(1 for r in base if r["restaurant"] == "Spice Garden") * 100, 1)
assert all("biryani" in r["food_item"].lower() for r in v.search_food(col, "biryani"))
spent = v.top_customers(col)
assert len(spent) == 3 and spent[0]["spent"] >= spent[1]["spent"]
assert v.cancel_order(col, 1) in (0, 1) and v.delete_order(col, 2) == 1
print("VARIATIONS PASSED")

import io, contextlib
ns2 = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(open("paper_version.py", encoding="utf-8").read(), "paper_version.py", "exec"), ns2)
ns2["box"].value = 300; ns2["do_filter"](None); assert len(ns2["df"]) > 0
ns2["do_export"](None); assert os.path.exists("filtered.csv"); os.remove("filtered.csv")
ns2["name"].value, ns2["food"].value, ns2["amt"].value = "Paper", "Tea", 30
n0 = col.count_documents({}); ns2["add"](None); assert col.count_documents({}) == n0 + 1
print("PAPER VERSION PASSED")

# ---------------- syllabus extras (run on a clean copy of the data) ----------------
import ai_demo
clean_db = fake["clean_db"]
clean_db["orders"].insert_many([dict(r) for r in rows])
col = clean_db["orders"]
types_seen, n_recent = ai_demo.bson_demo(clean_db)
assert types_seen["price"] == "Decimal128" and types_seen["joined"] == "datetime" and n_recent == 1
ms = ai_demo.monthly_sales(col)
assert [m["_id"] for m in ms] == ["2026-01", "2026-02", "2026-03"] and all(isinstance(m["sales"], int) for m in ms)
nxt = ai_demo.predict_next_month(ms)
assert isinstance(nxt, int)
ai_demo.save_prediction(clean_db, nxt)
assert clean_db["predictions"].count_documents({}) == 1
acc, lazy, chance = ai_demo.cancel_model(col)
assert 0 <= acc <= 1 and 0 <= chance <= 1
print("EXTRAS PASSED", types_seen, ms, nxt, acc, lazy, chance)
