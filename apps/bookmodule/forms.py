from django import forms
from django.core.exceptions import ValidationError

from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "price", "edition", "quantity", "pubdate", "rating", "publisher", "authors"]
        widgets = {
            "pubdate": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
            "authors": forms.CheckboxSelectMultiple,
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["publisher"].required = False
        self.fields["authors"].required = False
        self.fields["authors"].queryset = self.fields["authors"].queryset.order_by("name")
        if self.instance and self.instance.pk and not self.is_bound and self.instance.pubdate:
            self.initial["pubdate"] = self.instance.pubdate.strftime("%Y-%m-%dT%H:%M")

    def clean_price(self):
        price = self.cleaned_data["price"]
        if price < 0:
            raise ValidationError("Price cannot be negative.")
        return price

    def clean_quantity(self):
        quantity = self.cleaned_data["quantity"]
        if quantity < 0:
            raise ValidationError("Quantity cannot be negative.")
        return quantity

    def clean_rating(self):
        rating = self.cleaned_data["rating"]
        if not 1 <= rating <= 5:
            raise ValidationError("Rating must be between 1 and 5.")
        return rating

    def clean_edition(self):
        edition = self.cleaned_data["edition"]
        if edition < 1:
            raise ValidationError("Edition must be at least 1.")
        return edition\n