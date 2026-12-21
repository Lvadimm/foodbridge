from datetime import timedelta

import pytest
from django.core.management import call_command
from django.utils import timezone

from listings.models import Listing
from reservations.services import (
    ListingExpired,
    cancel_reservation,
    expire_overdue_listings,
    reserve_listing,
)

pytestmark = pytest.mark.django_db


@pytest.fixture
def make_listing(donor):
    def _make(hours, status=Listing.Status.AVAILABLE):
        return Listing.objects.create(
            donor=donor,
            title="Milk",
            category=Listing.Category.DAIRY,
            quantity=10,
            unit="litres",
            pickup_address="2 Dairy Lane",
            postcode="LS3 1AA",
            collection_deadline=timezone.now() + timedelta(hours=hours),
            status=status,
        )

    return _make


def test_reserving_after_deadline_expires_the_listing(make_listing, recipient):
    listing = make_listing(hours=-1)

    with pytest.raises(ListingExpired):
        reserve_listing(listing, recipient, timezone.now())

    listing.refresh_from_db()
    assert listing.status == Listing.Status.EXPIRED


def test_overdue_available_and_reserved_listings_expire(make_listing):
    old_available = make_listing(hours=-2)
    old_reserved = make_listing(hours=-2, status=Listing.Status.RESERVED)
    collected = make_listing(hours=-2, status=Listing.Status.COLLECTED)
    fresh = make_listing(hours=3)

    count = expire_overdue_listings()

    assert count == 2
    for listing, expected in [
        (old_available, Listing.Status.EXPIRED),
        (old_reserved, Listing.Status.EXPIRED),
        (collected, Listing.Status.COLLECTED),
        (fresh, Listing.Status.AVAILABLE),
    ]:
        listing.refresh_from_db()
        assert listing.status == expected


def test_expire_uses_the_given_time(make_listing):
    listing = make_listing(hours=2)

    expire_overdue_listings(now=timezone.now() + timedelta(hours=3))

    listing.refresh_from_db()
    assert listing.status == Listing.Status.EXPIRED


def test_management_command(make_listing, capsys):
    make_listing(hours=-1)

    call_command("expire_listings")

    assert "Expired 1 listing" in capsys.readouterr().out


def test_cancelling_after_deadline_leaves_listing_expired(make_listing, recipient):
    listing = make_listing(hours=2)
    reservation = reserve_listing(listing, recipient, timezone.now())

    cancel_reservation(reservation, recipient, now=timezone.now() + timedelta(hours=3))

    listing.refresh_from_db()
    assert listing.status == Listing.Status.EXPIRED
