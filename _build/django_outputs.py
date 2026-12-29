"""Runs real Django commands in the practice project (with a throw-away database) and returns what they print."""
import os
import pathlib
import subprocess
import sys

PROJ = pathlib.Path(__file__).resolve().parent.parent / "practice" / "django_restaurant"
_cache = {}


def run(*args):
    r = subprocess.run([sys.executable, "manage.py", *args], cwd=PROJ, capture_output=True, text=True, timeout=300)
    return (r.stdout + r.stderr).strip()


SCRIPT = r'''
from orders.models import Customer, Order, Restaurant
from django.db.models import Sum, Avg, Count, Q
print("A", Order.objects.count())
print("B", Order.objects.filter(status="Cancelled").count())
print("C", list(Order.objects.filter(amount__gte=900).values_list("id", "food_item", "amount")))
print("D", Order.objects.filter(food_item__icontains="biryani").count())
print("E", list(Order.objects.exclude(status="Cancelled").values("restaurant__name").annotate(revenue=Sum("amount")).order_by("-revenue")[:3]))
print("F", Order.objects.aggregate(total=Sum("amount"), average=Avg("amount")))
aman = Customer.objects.get(name="Aman")
print("G", aman.orders.count(), "|", [str(o) for o in aman.orders.all()[:2]])
print("H", Order.objects.get(pk=1).restaurant.name, "|", Order.objects.get(pk=1).restaurant.city)
print("I", list(Order.objects.filter(restaurant__city="Delhi", amount__gte=500).values_list("id", flat=True)))
print("J", Order.objects.filter(Q(status="Cancelled") | Q(amount__gte=900)).count())
print("K", list(Order.objects.values("customer__name").annotate(n=Count("id")).order_by("-n")[:2]))
print("L", Order.objects.filter(pk=1).update(status="Delivered"))
print("M", Order.objects.filter(order_date__range=["2026-01-01", "2026-01-31"]).count())
r = Restaurant.objects.create(name="Test Cafe", city="Pune"); print("N", r.id, r)
r.name = "Test Cafe 2"; r.save(); print("O", Restaurant.objects.get(pk=r.id).name)
print("P", r.delete()[0])
from django.test import RequestFactory
from django.http import HttpResponse, JsonResponse
req = RequestFactory().get("/hello/?name=Aman", HTTP_USER_AGENT="TestBrowser")
print("Q", req.method, "|", req.path, "|", req.GET["name"], "|", req.headers["User-Agent"], "|", req.META["REMOTE_ADDR"])
res = HttpResponse("Created!", status=201, content_type="text/plain"); res["X-Note"] = "hi"
print("R", res.status_code, "|", res["Content-Type"], "|", res["X-Note"])
print("S", JsonResponse({"orders": 40}).content.decode(), "|", JsonResponse({"orders": 40})["Content-Type"])
'''


def get():
    if _cache:
        return _cache
    db = PROJ / "db.sqlite3"
    run("migrate", "-v", "0")
    run("seed_orders")
    text = run("shell", "-c", SCRIPT)
    for line in text.splitlines():
        if len(line) > 2 and line[0] in "ABCDEFGHIJKLMNOPQRS" and line[1] == " ":
            _cache[line[0]] = line[2:]
    _cache["test"] = run("test", "-v", "0")
    if db.exists():
        db.unlink()
    for d in PROJ.rglob("__pycache__"):
        import shutil
        shutil.rmtree(d, ignore_errors=True)
    return _cache


if __name__ == "__main__":
    for k, v in get().items():
        print(k, "->", v)
