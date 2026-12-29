from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Customer, Order, Restaurant


class DashboardTests(TestCase):
    def setUp(self):
        self.r1 = Restaurant.objects.create(name="Spice Garden", city="Delhi")
        self.r2 = Restaurant.objects.create(name="Pizza Palace", city="Mumbai")
        self.aman = Customer.objects.create(name="Aman")
        Order.objects.create(customer=self.aman, restaurant=self.r1, food_item="Naan", quantity=2, amount=500)
        Order.objects.create(customer=self.aman, restaurant=self.r2, food_item="Pizza", quantity=1, amount=300)
        Order.objects.create(customer=self.aman, restaurant=self.r2, food_item="Pasta", quantity=1, amount=900, status="Cancelled")

    def test_top_restaurants_leaves_out_cancelled_orders(self):
        response = self.client.get(reverse("dashboard"))
        top = list(response.context["top3"])
        self.assertEqual(top[0]["restaurant__name"], "Spice Garden")     # 500
        self.assertEqual(top[1]["revenue"], 300)                          # the cancelled 900 is ignored

    def test_minimum_amount_filter(self):
        response = self.client.get(reverse("dashboard"), {"min": "400"})
        self.assertEqual(len(response.context["orders"]), 2)              # 500 and 900

    def test_cancelled_percentage(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.context["cancelled_pct"], 33.3)

    def test_customer_history_and_404(self):
        ok = self.client.get(reverse("customer_history", args=[self.aman.id]))
        self.assertContains(ok, "Aman")
        self.assertEqual(self.client.get(reverse("customer_history", args=[999])).status_code, 404)

    def test_export_csv(self):
        response = self.client.get(reverse("export_csv"), {"min": "400"})
        self.assertEqual(response["Content-Type"], "text/csv")
        lines = response.content.decode().strip().splitlines()
        self.assertEqual(len(lines), 3)                                   # header + 2 rows

    def test_add_order_needs_login_then_saves(self):
        url = reverse("add_order")
        self.assertEqual(self.client.get(url).status_code, 302)           # sent to the login page
        User.objects.create_user("tester", password="pass12345")
        self.client.login(username="tester", password="pass12345")
        data = {"customer": self.aman.id, "restaurant": self.r1.id, "food_item": "Tea",
                "quantity": 1, "amount": 20, "status": "Delivered"}
        self.assertRedirects(self.client.post(url, data), reverse("dashboard"))
        self.assertEqual(Order.objects.count(), 4)

    def test_form_rejects_zero_amount(self):
        User.objects.create_user("tester", password="pass12345")
        self.client.login(username="tester", password="pass12345")
        data = {"customer": self.aman.id, "restaurant": self.r1.id, "food_item": "Tea",
                "quantity": 1, "amount": 0, "status": "Delivered"}
        response = self.client.post(reverse("add_order"), data)
        self.assertContains(response, "Amount must be more than 0.")
        self.assertEqual(Order.objects.count(), 3)

    def test_session_counter(self):
        self.client.get(reverse("dashboard"))
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.context["visits"], 2)
