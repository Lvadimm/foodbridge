from django import forms
from django.utils import timezone

from core.forms import BootstrapFormMixin

from .models import Listing


class ListingForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Listing
        fields = (
            "title",
            "category",
            "quantity",
            "unit",
            "description",
            "pickup_address",
            "postcode",
            "collection_deadline",
        )
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
            "collection_deadline": forms.DateTimeInput(attrs={"type": "datetime-local"}),
        }

    def clean_collection_deadline(self):
        deadline = self.cleaned_data["collection_deadline"]
        if deadline <= timezone.now():
            raise forms.ValidationError("The collection deadline must be in the future.")
        return deadline
