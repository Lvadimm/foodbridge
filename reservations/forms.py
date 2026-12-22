from django import forms

from core.forms import BootstrapFormMixin


class ReserveForm(BootstrapFormMixin, forms.Form):
    pickup_time = forms.DateTimeField(
        label="When will you collect?",
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"}),
    )

    def __init__(self, *args, listing, **kwargs):
        self.listing = listing
        super().__init__(*args, **kwargs)

    def clean_pickup_time(self):
        pickup_time = self.cleaned_data["pickup_time"]
        if pickup_time > self.listing.collection_deadline:
            raise forms.ValidationError("Pick a time before the collection deadline.")
        return pickup_time
