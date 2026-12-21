from django.contrib import admin

from .models import Reservation


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("listing", "recipient", "pickup_time", "status", "created_at")
    list_filter = ("status",)
