import csv

from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import OrderForm
from .models import Customer, Order


def get_filtered_orders(request):
    """Task 2: read ?min=300 from the address bar and keep orders with amount >= 300."""
    text = request.GET.get("min", "0")
    min_amount = int(text) if text.isdigit() else 0
    orders = Order.objects.filter(amount__gte=min_amount).select_related("customer", "restaurant")
    return orders, min_amount


def dashboard(request):
    request.session["visits"] = request.session.get("visits", 0) + 1       # sessions demo (Unit VI)

    orders, min_amount = get_filtered_orders(request)                       # Task 2
    delivered = Order.objects.exclude(status="Cancelled")

    top3 = (delivered.values("restaurant__name")                            # Task 1
            .annotate(revenue=Sum("amount")).order_by("-revenue")[:3])

    popular = (Order.objects.values("food_item")                            # Task 3
               .annotate(total_qty=Sum("quantity")).order_by("-total_qty").first())

    total = Order.objects.count()                                           # Task 4
    cancelled = Order.objects.filter(status="Cancelled").count()
    cancelled_pct = round(cancelled / total * 100, 1) if total else 0

    city_sales = list(delivered.values("restaurant__city")                  # Task 5
                      .annotate(sales=Sum("amount")).order_by("-sales"))
    biggest = city_sales[0]["sales"] if city_sales else 1
    for row in city_sales:
        row["width"] = round(row["sales"] / biggest * 100)                  # bar length in %

    context = {
        "top3": top3, "popular": popular, "cancelled_pct": cancelled_pct,
        "city_sales": city_sales, "orders": orders, "min_amount": min_amount,
        "customers": Customer.objects.order_by("name"),                     # links for Task 6
        "visits": request.session["visits"],
    }
    return render(request, "orders/dashboard.html", context)


def customer_history(request, customer_id):                                 # Task 6
    customer = get_object_or_404(Customer, id=customer_id)
    orders = customer.orders.select_related("restaurant").order_by("-order_date")
    return render(request, "orders/customer_history.html", {"customer": customer, "orders": orders})


def export_csv(request):                                                    # Task 7
    orders, _ = get_filtered_orders(request)
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="filtered_orders.csv"'
    writer = csv.writer(response)
    writer.writerow(["id", "customer", "restaurant", "city", "food_item", "quantity", "amount", "status", "date"])
    for o in orders:
        writer.writerow([o.id, o.customer.name, o.restaurant.name, o.restaurant.city,
                         o.food_item, o.quantity, o.amount, o.status, o.order_date])
    return response


@login_required                                                             # Task 8 (login = bonus)
def add_order(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("dashboard")                                    # POST -> redirect
    else:
        form = OrderForm()
    return render(request, "orders/add_order.html", {"form": form})
