from django.contrib import admin

from .models import Customer, Order, Restaurant

admin.site.register(Restaurant)
admin.site.register(Customer)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "restaurant", "food_item", "amount", "status")
    list_filter = ("status", "restaurant")
    search_fields = ("customer__name", "food_item")
