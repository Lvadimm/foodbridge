from django.contrib import admin, messages
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class FoodBridgeUserAdmin(UserAdmin):
    list_display = ("username", "email", "organisation_name", "role", "is_active")
    list_filter = ("role", "is_active")
    search_fields = ("username", "email", "organisation_name")

    actions = ["suspend_accounts", "reactivate_accounts"]

    fieldsets = UserAdmin.fieldsets + (
        ("FoodBridge", {"fields": ("role", "organisation_name", "phone", "postcode")}),
    )

    @admin.action(description="Suspend selected accounts")
    def suspend_accounts(self, request, queryset):
        # Never let an admin lock themselves out by accident.
        queryset = queryset.exclude(pk=request.user.pk)
        count = queryset.update(is_active=False)
        self.message_user(request, f"Suspended {count} account(s).", messages.WARNING)

    @admin.action(description="Reactivate selected accounts")
    def reactivate_accounts(self, request, queryset):
        count = queryset.update(is_active=True)
        self.message_user(request, f"Reactivated {count} account(s).", messages.SUCCESS)
