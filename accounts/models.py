from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models


class FoodBridgeUserManager(UserManager):
    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault("role", User.Role.ADMIN)
        return super().create_superuser(username, email, password, **extra_fields)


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

    objects = FoodBridgeUserManager()

    def __str__(self):
        return self.organisation_name or self.username

    @property
    def is_donor(self):
        return self.role == self.Role.DONOR

    @property
    def is_recipient(self):
        return self.role == self.Role.RECIPIENT
