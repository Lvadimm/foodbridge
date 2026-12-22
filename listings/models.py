from django.conf import settings
from django.db import models


class Listing(models.Model):
    """Surplus food a donor has put up for collection."""

    class Category(models.TextChoices):
        BAKERY = "bakery", "Bakery"
        FRUIT_VEG = "fruit_veg", "Fruit and veg"
        DAIRY = "dairy", "Dairy"
        MEAT_FISH = "meat_fish", "Meat and fish"
        PREPARED = "prepared", "Prepared meals"
        PACKAGED = "packaged", "Packaged"
        OTHER = "other", "Other"

    class Status(models.TextChoices):
        AVAILABLE = "available", "Available"
        RESERVED = "reserved", "Reserved"
        COLLECTED = "collected", "Collected"
        EXPIRED = "expired", "Expired"

    donor = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="listings"
    )
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True, help_text="Allergens, storage notes")
    category = models.CharField(max_length=20, choices=Category.choices)
    quantity = models.PositiveIntegerField()
    unit = models.CharField(max_length=20, help_text="kg, items, portions, crates")
    pickup_address = models.CharField(max_length=200)
    postcode = models.CharField(max_length=10)
    collection_deadline = models.DateTimeField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.AVAILABLE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["collection_deadline"]

    def __str__(self):
        return self.title

    @property
    def can_be_edited(self):
        return self.status == self.Status.AVAILABLE

    @property
    def active_reservation(self):
        return self.reservations.filter(status="active").select_related("recipient").first()
