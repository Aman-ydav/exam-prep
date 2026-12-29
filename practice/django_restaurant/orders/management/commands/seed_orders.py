"""python manage.py seed_orders   ->  fills the database with practice data (same data as the MongoDB practice)."""
import random
from datetime import date

from django.core.management.base import BaseCommand

from orders.models import Customer, Order, Restaurant

RESTAURANTS = {
    "Spice Garden":    ("Delhi",     {"Butter Chicken": 320, "Paneer Tikka": 240, "Naan": 40}),
    "Burger Hub":      ("Delhi",     {"Cheese Burger": 180, "French Fries": 90, "Cold Coffee": 110}),
    "Pizza Palace":    ("Mumbai",    {"Margherita Pizza": 350, "Garlic Bread": 120, "Pasta": 210}),
    "Tandoori Nights": ("Mumbai",    {"Chicken Tikka": 290, "Butter Naan": 50, "Dal Makhani": 200}),
    "Biryani House":   ("Hyderabad", {"Chicken Biryani": 280, "Veg Biryani": 220, "Raita": 40}),
    "Dosa Corner":     ("Bengaluru", {"Masala Dosa": 110, "Idli Sambar": 70, "Filter Coffee": 50}),
}
CUSTOMERS = ["Aman", "Riya", "Karan", "Neha", "Rahul", "Simran", "Vikas", "Pooja"]


class Command(BaseCommand):
    help = "Create practice restaurants, customers and 40 orders"

    def handle(self, *args, **options):
        Order.objects.all().delete()
        Restaurant.objects.all().delete()
        Customer.objects.all().delete()
        rest = {name: Restaurant.objects.create(name=name, city=city) for name, (city, _) in RESTAURANTS.items()}
        cust = {name: Customer.objects.create(name=name) for name in CUSTOMERS}
        rng = random.Random(7)
        for _ in range(40):
            name = rng.choice(list(RESTAURANTS))
            _, menu = RESTAURANTS[name]
            food = rng.choice(list(menu))
            qty = rng.randint(1, 4)
            Order.objects.create(
                customer=cust[rng.choice(CUSTOMERS)], restaurant=rest[name], food_item=food,
                quantity=qty, amount=menu[food] * qty,
                status="Cancelled" if rng.random() < 0.15 else "Delivered",
                order_date=date(2026, rng.randint(1, 3), rng.randint(1, 28)),
            )
        self.stdout.write(self.style.SUCCESS(f"Created {Order.objects.count()} orders"))
