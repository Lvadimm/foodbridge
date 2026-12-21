from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class FoodBridgeUserAdmin(UserAdmin):
    list_display = ("username", "email", "organisation_name", "role", "is_active")
    list_filter = ("role", "is_active")
    search_fields = ("username", "email", "organisation_name")

    fieldsets = UserAdmin.fieldsets + (
        ("FoodBridge", {"fields": ("role", "organisation_name", "phone", "postcode")}),
    )
