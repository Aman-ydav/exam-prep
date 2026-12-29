from datetime import date

from django.db import models


class Restaurant(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Customer(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Order(models.Model):
    STATUS_CHOICES = [("Delivered", "Delivered"), ("Cancelled", "Cancelled")]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="orders")
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name="orders")
    food_item = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField(default=1)
    amount = models.PositiveIntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Delivered")
    order_date = models.DateField(default=date.today)

    def __str__(self):
        return f"Order {self.id}: {self.customer} - {self.food_item}"
