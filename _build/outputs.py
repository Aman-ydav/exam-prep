"""Runs the practice solutions against a pretend MongoDB and returns the REAL outputs, so pages never show invented results."""
import contextlib
import io
import os
import sys

os.environ["MPLBACKEND"] = "Agg"
import mongomock
import pymongo

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent / "practice" / "mongo"))
import seed_data  # noqa: E402

_cache = {}


def get():
    if _cache:
        return _cache
    rows = seed_data.make_orders()
    fake = mongomock.MongoClient()
    fake["restaurant_db"]["orders"].insert_many([dict(r) for r in rows])
    pymongo.MongoClient = lambda *a, **k: fake
    mongomock.MongoClient = pymongo.MongoClient
    ns = {}
    text = open(sys.path[0] + "/restaurant_dashboard.py", encoding="utf-8").read()
    with contextlib.redirect_stdout(io.StringIO()) as first:
        exec(compile(text, "restaurant_dashboard.py", "exec"), ns)
    o = {}
    o["peek"] = first.getvalue().strip()
    o["t1"] = ns["top_restaurants"]()[["restaurant", "revenue"]].to_string()  # real MongoDB lists _id first
    with contextlib.redirect_stdout(io.StringIO()) as s:
        ns["apply_filter"](600)
    o["t2"] = s.getvalue().split("\n")[0] + "\n" + ns["filtered_df"].head(4).to_string()
    best = ns["most_popular_food"]()
    o["t3"] = f"Most popular: {best['_id']} - {best['total_qty']} plates"
    o["t4"] = f"Cancelled orders: {ns['cancelled_percentage']():.1f}%"
    o["t5"] = ns["city_sales"]()[["city", "sales"]].to_string()
    import pandas as pd
    hist = pd.DataFrame(list(fake["restaurant_db"]["orders"].find({"customer": "Aman"}, {"_id": 0}).sort("order_date", -1)))
    o["t6"] = hist[["order_id", "restaurant", "food_item", "amount", "status", "order_date"]].head(4).to_string()
    with contextlib.redirect_stdout(io.StringIO()):
        ns["export_csv"](None)
    o["t7"] = f"Saved {len(ns['filtered_df'])} orders to filtered_orders.csv"
    if os.path.exists("filtered_orders.csv"):
        os.remove("filtered_orders.csv")
    ns["f_customer"].value, ns["f_food"].value, ns["f_amount"].value = "Priya", "Masala Dosa", 220
    before = fake["restaurant_db"]["orders"].count_documents({})
    with contextlib.redirect_stdout(io.StringIO()):
        ns["add_order"](None)
    after = fake["restaurant_db"]["orders"].count_documents({})
    assert after == before + 1
    o["t8"] = f"Added order {after} - total orders now: {after}"
    import ai_demo
    clean = fake["extras_db"]
    clean["orders"].insert_many([dict(r) for r in rows])
    types_seen, _ = ai_demo.bson_demo(clean)
    o["types"] = "\n".join(f"{k:8} -> {v}" for k, v in types_seen.items())
    ms = ai_demo.monthly_sales(clean["orders"])
    o["monthly"] = "\n".join(f"{m['_id']}  sales = {m['sales']}" for m in ms)
    o["predict"] = ai_demo.predict_next_month(ms)
    acc, lazy, chance = ai_demo.cancel_model(clean["orders"])
    o["ml"] = f"model accuracy      : {acc}\nalways-guess-Delivered: {lazy}\nchance a Rs 1400, 4-plate order is cancelled: {chance}"
    o["total"] = len(rows)
    _cache.update(o)
    return _cache
