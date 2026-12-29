# The SHORT version - about what you can write by hand in the exam. Same 8 tasks.
from pymongo import MongoClient
import pandas as pd
import matplotlib.pyplot as plt
import ipywidgets as w
from IPython.display import display, clear_output

orders = MongoClient()["restaurant_db"]["orders"]

# 1. top 3 restaurants by revenue
def top3():
    p = [{"$match": {"status": {"$ne": "Cancelled"}}},
         {"$group": {"_id": "$restaurant", "revenue": {"$sum": "$amount"}}},
         {"$sort": {"revenue": -1}}, {"$limit": 3}]
    return pd.DataFrame(orders.aggregate(p))
display(top3())

# 3. most popular food     4. cancelled %
p = [{"$group": {"_id": "$food_item", "qty": {"$sum": "$quantity"}}}, {"$sort": {"qty": -1}}, {"$limit": 1}]
print("Popular:", list(orders.aggregate(p))[0])
print("Cancelled %:", orders.count_documents({"status": "Cancelled"}) / orders.count_documents({}) * 100)

# 5. city-wise sales chart
p = [{"$group": {"_id": "$city", "sales": {"$sum": "$amount"}}}]
d = pd.DataFrame(orders.aggregate(p))
plt.bar(d["_id"], d["sales"]); plt.title("City-wise sales"); plt.show()

# 2 + 7. min amount filter + CSV button
df = pd.DataFrame(); out = w.Output(); box = w.IntText(description="Min amount")
def do_filter(b):
    global df
    df = pd.DataFrame(orders.find({"amount": {"$gte": box.value}}, {"_id": 0}))
    with out: clear_output(); display(df)
def do_export(b): df.to_csv("filtered.csv", index=False)
b1 = w.Button(description="Filter"); b1.on_click(do_filter)
b2 = w.Button(description="Export CSV"); b2.on_click(do_export)
display(box, b1, b2, out)

# 6. customer history
menu = w.Dropdown(options=orders.distinct("customer"))
def history(c): display(pd.DataFrame(orders.find({"customer": c}, {"_id": 0})))
w.interact(history, c=menu)

# 8. add order form
name, food, amt = w.Text(description="Customer"), w.Text(description="Food"), w.IntText(description="Amount")
def add(b):
    orders.insert_one({"order_id": orders.count_documents({}) + 1, "customer": name.value,
                       "food_item": food.value, "amount": amt.value, "status": "Delivered"})
b3 = w.Button(description="Add order"); b3.on_click(add)
display(name, food, amt, b3)
