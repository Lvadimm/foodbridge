from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """FoodBridge user. Every account is a donor, a recipient or an admin."""

    class Role(models.TextChoices):
        DONOR = "donor", "Food donor"
        RECIPIENT = "recipient", "Recipient organisation"
        ADMIN = "admin", "Admin"

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.DONOR)
    organisation_name = models.CharField(max_length=120, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    postcode = models.CharField(max_length=10, blank=True)

    def __str__(self):
        return self.organisation_name or self.username

    @property
    def is_donor(self):
        return self.role == self.Role.DONOR

    @property
    def is_recipient(self):
        return self.role == self.Role.RECIPIENT
