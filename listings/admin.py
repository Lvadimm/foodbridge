from django.contrib import admin

from .models import Listing


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ("title", "donor", "category", "quantity", "status", "collection_deadline")
    list_filter = ("status", "category")
    search_fields = ("title", "postcode", "donor__organisation_name")
