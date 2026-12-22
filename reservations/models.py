from django.conf import settings
from django.db import models

from listings.models import Listing


class Reservation(models.Model):
    """A recipient's booking to collect a listing."""

    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        CANCELLED = "cancelled", "Cancelled"
        COLLECTED = "collected", "Collected"

    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name="reservations")
    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reservations"
    )
    pickup_time = models.DateTimeField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE)
    created_at = models.DateTimeField(auto_now_add=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    collected_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["pickup_time"]

    def __str__(self):
        return f"{self.listing} for {self.recipient}"
