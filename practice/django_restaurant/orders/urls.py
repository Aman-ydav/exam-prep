from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("customer/<int:customer_id>/", views.customer_history, name="customer_history"),
    path("export/", views.export_csv, name="export_csv"),
    path("add/", views.add_order, name="add_order"),
]
