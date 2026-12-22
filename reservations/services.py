"""
All status changes for reservations go through these functions, so the rules
live in one place and views never set a status directly.
"""

from django.db import IntegrityError, transaction
from django.utils import timezone

from listings.models import Listing

from .models import Reservation


class ReservationError(Exception):
    """Base class for anything that stops a reservation going through."""


class NotAllowed(ReservationError):
    pass


class AlreadyReserved(ReservationError):
    def __init__(self):
        super().__init__("Sorry, this food has already been reserved by someone else.")


@transaction.atomic
def reserve_listing(listing, recipient, pickup_time):
    if not recipient.is_recipient:
        raise NotAllowed("Only recipient organisations can reserve food.")

    # Re-read the listing with a row lock. The copy we were given may be out of date
    # if someone else reserved it a moment ago. (SQLite ignores the lock, which is
    # why the unique constraint below is the final safety net.)
    listing = Listing.objects.select_for_update().get(pk=listing.pk)
    if listing.status != Listing.Status.AVAILABLE:
        raise AlreadyReserved()

    try:
        with transaction.atomic():
            reservation = Reservation.objects.create(
                listing=listing, recipient=recipient, pickup_time=pickup_time
            )
    except IntegrityError:
        raise AlreadyReserved() from None

    listing.status = Listing.Status.RESERVED
    listing.save(update_fields=["status", "updated_at"])
    return reservation


@transaction.atomic
def cancel_reservation(reservation, user, now=None):
    now = now or timezone.now()
    if reservation.recipient != user:
        raise NotAllowed("You can only cancel your own reservations.")
    if reservation.status != Reservation.Status.ACTIVE:
        raise NotAllowed("This reservation is no longer active.")

    reservation.status = Reservation.Status.CANCELLED
    reservation.cancelled_at = now
    reservation.save(update_fields=["status", "cancelled_at"])

    listing = reservation.listing
    listing.status = Listing.Status.AVAILABLE
    listing.save(update_fields=["status", "updated_at"])
    return reservation
