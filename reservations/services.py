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


class ListingExpired(ReservationError):
    def __init__(self):
        super().__init__("This listing has expired and can no longer be reserved.")


class AlreadyReserved(ReservationError):
    def __init__(self):
        super().__init__("Sorry, this food has already been reserved by someone else.")


def reserve_listing(listing, recipient, pickup_time, now=None):
    now = now or timezone.now()
    if not recipient.is_recipient:
        raise NotAllowed("Only recipient organisations can reserve food.")

    # Expire outside the booking transaction, otherwise raising would roll it back.
    if listing.collection_deadline <= now:
        _expire(listing)
        raise ListingExpired()

    with transaction.atomic():
        # Re-read the listing with a row lock. The copy we were given may be out of
        # date if someone else reserved it a moment ago. (SQLite ignores the lock,
        # which is why the unique constraint below is the final safety net.)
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
    if listing.collection_deadline <= now:
        listing.status = Listing.Status.EXPIRED
    else:
        listing.status = Listing.Status.AVAILABLE
    listing.save(update_fields=["status", "updated_at"])
    return reservation


@transaction.atomic
def mark_collected(reservation, donor, now=None):
    now = now or timezone.now()
    listing = reservation.listing
    if listing.donor != donor:
        raise NotAllowed("Only the donor who listed this food can mark it collected.")
    if reservation.status != Reservation.Status.ACTIVE:
        raise NotAllowed("Only an active reservation can be marked collected.")
    if listing.collection_deadline <= now:
        raise ListingExpired()

    reservation.status = Reservation.Status.COLLECTED
    reservation.collected_at = now
    reservation.save(update_fields=["status", "collected_at"])

    listing.status = Listing.Status.COLLECTED
    listing.save(update_fields=["status", "updated_at"])
    return reservation


def expire_overdue_listings(now=None):
    """Mark every available or reserved listing past its deadline as expired."""
    now = now or timezone.now()
    return Listing.objects.filter(
        status__in=[Listing.Status.AVAILABLE, Listing.Status.RESERVED],
        collection_deadline__lte=now,
    ).update(status=Listing.Status.EXPIRED, updated_at=now)


def _expire(listing):
    listing.status = Listing.Status.EXPIRED
    listing.save(update_fields=["status", "updated_at"])
