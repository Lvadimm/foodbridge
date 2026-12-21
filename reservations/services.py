"""
All status changes for reservations go through these functions, so the rules
live in one place and views never set a status directly.
"""

from django.db import transaction

from listings.models import Listing

from .models import Reservation


class ReservationError(Exception):
    """Base class for anything that stops a reservation going through."""


class NotAllowed(ReservationError):
    pass


@transaction.atomic
def reserve_listing(listing, recipient, pickup_time):
    if not recipient.is_recipient:
        raise NotAllowed("Only recipient organisations can reserve food.")

    reservation = Reservation.objects.create(
        listing=listing, recipient=recipient, pickup_time=pickup_time
    )
    listing.status = Listing.Status.RESERVED
    listing.save(update_fields=["status", "updated_at"])
    return reservation
