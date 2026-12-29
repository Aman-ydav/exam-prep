from django import forms

from .models import Order


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["customer", "restaurant", "food_item", "quantity", "amount", "status"]

    def clean_amount(self):                      # runs automatically for the "amount" field
        amount = self.cleaned_data["amount"]
        if amount <= 0:
            raise forms.ValidationError("Amount must be more than 0.")
        return amount
