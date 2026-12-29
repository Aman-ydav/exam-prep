# %% [markdown]
# # Customer Restaurant Orders Dashboard  (MongoDB + Python + Jupyter)
# One notebook, 8 small tasks. Run the cells from top to bottom.
# Before this: run `python seed_data.py` once, so the data is in MongoDB.

# %% [markdown]
# ## Step 0 - Connect to MongoDB and look at the data

# %%
from pymongo import MongoClient
import pandas as pd
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, clear_output

client = MongoClient("mongodb://localhost:27017/")   # 27017 is MongoDB's normal door number
db = client["restaurant_db"]                         # the database
orders = db["orders"]                                # the collection (like a table)

print("Total orders:", orders.count_documents({}))
print(orders.find_one({}, {"_id": 0}))               # peek at one document

# %% [markdown]
# ## Task 1 - Top 3 restaurants by revenue
# Cancelled orders earn no money, so we leave them out first.

# %%
def top_restaurants(n=3):
    pipeline = [
        {"$match": {"status": {"$ne": "Cancelled"}}},                  # 1. drop cancelled orders
        {"$group": {"_id": "$restaurant",                              # 2. one group per restaurant
                    "revenue": {"$sum": "$amount"}}},                  #    add up the amounts
        {"$sort": {"revenue": -1}},                                    # 3. biggest first
        {"$limit": n},                                                 # 4. keep only the top n
    ]
    df = pd.DataFrame(list(orders.aggregate(pipeline)))
    return df.rename(columns={"_id": "restaurant"})

top_restaurants()

# %% [markdown]
# ## Task 2 - Minimum order amount filter  (+ remembers the result for Task 7)

# %%
filtered_df = pd.DataFrame()          # the export button (Task 7) will save this

def apply_filter(min_amount):
    global filtered_df
    rows = list(orders.find({"amount": {"$gte": min_amount}}, {"_id": 0}))
    filtered_df = pd.DataFrame(rows)
    print(len(filtered_df), "orders with amount >=", min_amount)
    display(filtered_df)

amount_slider = widgets.IntSlider(value=0, min=0, max=1500, step=50, description="Min amount")
widgets.interact(apply_filter, min_amount=amount_slider)

# %% [markdown]
# ## Task 3 - Most popular food item
# "Popular" = ordered the most times, so we add up the quantity.

# %%
def most_popular_food():
    pipeline = [
        {"$group": {"_id": "$food_item", "total_qty": {"$sum": "$quantity"}}},
        {"$sort": {"total_qty": -1}},
        {"$limit": 1},
    ]
    return list(orders.aggregate(pipeline))[0]

best = most_popular_food()
print("Most popular:", best["_id"], "-", best["total_qty"], "plates")

# %% [markdown]
# ## Task 4 - Percentage of cancelled orders

# %%
def cancelled_percentage():
    total = orders.count_documents({})
    cancelled = orders.count_documents({"status": "Cancelled"})
    return cancelled / total * 100

print(f"Cancelled orders: {cancelled_percentage():.1f}%")

# %% [markdown]
# ## Task 5 - City-wise sales chart

# %%
def city_sales():
    pipeline = [
        {"$match": {"status": {"$ne": "Cancelled"}}},
        {"$group": {"_id": "$city", "sales": {"$sum": "$amount"}}},
        {"$sort": {"sales": -1}},
    ]
    df = pd.DataFrame(list(orders.aggregate(pipeline)))
    return df.rename(columns={"_id": "city"})

def draw_city_chart():
    df = city_sales()
    plt.figure(figsize=(6, 3.5))
    plt.bar(df["city"], df["sales"], color="seagreen")
    plt.title("City-wise sales")
    plt.xlabel("City")
    plt.ylabel("Sales (Rs)")
    plt.show()

draw_city_chart()

# %% [markdown]
# ## Task 6 - Customer-wise order history (pick a customer from a menu)

# %%
def show_history(customer):
    rows = list(orders.find({"customer": customer}, {"_id": 0}).sort("order_date", -1))
    display(pd.DataFrame(rows))

customer_menu = widgets.Dropdown(options=sorted(orders.distinct("customer")), description="Customer")
widgets.interact(show_history, customer=customer_menu)

# %% [markdown]
# ## Task 7 - Button to export the filtered orders to CSV
# Move the slider in Task 2 first, then press this button.

# %%
export_btn = widgets.Button(description="Export to CSV", button_style="info")
export_msg = widgets.Output()

def export_csv(_button):
    with export_msg:
        clear_output()
        if filtered_df.empty:
            print("Nothing to export. Use the filter in Task 2 first.")
        else:
            filtered_df.to_csv("filtered_orders.csv", index=False)
            print("Saved", len(filtered_df), "orders to filtered_orders.csv")

export_btn.on_click(export_csv)
display(export_btn, export_msg)

# %% [markdown]
# ## Task 8 - Add a new order with an interactive form

# %%
f_customer = widgets.Text(description="Customer")
f_restaurant = widgets.Dropdown(options=sorted(orders.distinct("restaurant")), description="Restaurant")
f_food = widgets.Text(description="Food item")
f_qty = widgets.IntText(value=1, description="Quantity")
f_amount = widgets.IntText(value=0, description="Amount")
f_status = widgets.Dropdown(options=["Delivered", "Cancelled"], description="Status")
add_btn = widgets.Button(description="Add order", button_style="success")
add_msg = widgets.Output()

def add_order(_button):
    with add_msg:
        clear_output()
        if not f_customer.value.strip() or not f_food.value.strip():
            print("Please fill in the customer and the food item.")
            return
        last = orders.find_one(sort=[("order_id", -1)])                 # biggest order_id so far
        new_doc = {
            "order_id": (last["order_id"] + 1) if last else 1,
            "customer": f_customer.value.strip(),
            "restaurant": f_restaurant.value,
            "city": orders.find_one({"restaurant": f_restaurant.value})["city"],
            "food_item": f_food.value.strip(),
            "quantity": f_qty.value,
            "amount": f_amount.value,
            "status": f_status.value,
            "order_date": pd.Timestamp.today().strftime("%Y-%m-%d"),
        }
        orders.insert_one(new_doc)
        print("Added order", new_doc["order_id"], "- total orders now:", orders.count_documents({}))

add_btn.on_click(add_order)
display(widgets.VBox([f_customer, f_restaurant, f_food, f_qty, f_amount, f_status, add_btn, add_msg]))
