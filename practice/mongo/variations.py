"""Likely follow-up questions. Each function takes the `orders` collection and returns an answer."""

def revenue_in_city(orders, city):                       # "Show total revenue of one city"
    p = [{"$match": {"city": city, "status": "Delivered"}},
         {"$group": {"_id": None, "revenue": {"$sum": "$amount"}}}]
    r = list(orders.aggregate(p))
    return r[0]["revenue"] if r else 0

def average_order_value(orders):                         # "Average order value per customer"
    p = [{"$match": {"status": "Delivered"}},
         {"$group": {"_id": "$customer", "avg_amount": {"$avg": "$amount"}}},
         {"$sort": {"avg_amount": -1}}]
    return list(orders.aggregate(p))

def orders_per_month(orders):                            # "Number of orders in each month"
    p = [{"$group": {"_id": {"$substr": ["$order_date", 0, 7]}, "orders": {"$sum": 1}}},
         {"$sort": {"_id": 1}}]
    return list(orders.aggregate(p))

def cancel_rate_per_restaurant(orders):                  # "Cancelled % of each restaurant"
    p = [{"$group": {"_id": "$restaurant", "total": {"$sum": 1},
                     "cancelled": {"$sum": {"$cond": [{"$eq": ["$status", "Cancelled"]}, 1, 0]}}}}]
    return {r["_id"]: round(r["cancelled"] / r["total"] * 100, 1) for r in orders.aggregate(p)}

def search_food(orders, text):                           # "Search orders whose food name contains ..."
    return list(orders.find({"food_item": {"$regex": text, "$options": "i"}}, {"_id": 0}))

def top_customers(orders, n=3):                          # "Top 3 customers by money spent"
    p = [{"$match": {"status": "Delivered"}},
         {"$group": {"_id": "$customer", "spent": {"$sum": "$amount"}}},
         {"$sort": {"spent": -1}}, {"$limit": n}]
    return list(orders.aggregate(p))

def cancel_order(orders, order_id):                      # "Cancel an order"
    return orders.update_one({"order_id": order_id}, {"$set": {"status": "Cancelled"}}).modified_count

def delete_order(orders, order_id):                      # "Delete an order"
    return orders.delete_one({"order_id": order_id}).deleted_count
