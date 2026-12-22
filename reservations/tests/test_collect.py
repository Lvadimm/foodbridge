from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from conftest import make_user
from listings.models import Listing
from reservations.models import Reservation
from reservations.services import ListingExpired, NotAllowed, mark_collected, reserve_listing

pytestmark = pytest.mark.django_db


@pytest.fixture
def reservation(donor, recipient):
    listing = Listing.objects.create(
        donor=donor,
        title="Sandwiches",
        category=Listing.Category.PREPARED,
        quantity=30,
        unit="items",
        pickup_address="Station Cafe",
        postcode="LS1 4DY",
        collection_deadline=timezone.now() + timedelta(hours=3),
    )
    return reserve_listing(listing, recipient, timezone.now() + timedelta(hours=1))


def test_donor_marks_reservation_collected(reservation, donor):
    mark_collected(reservation, donor)

    reservation.refresh_from_db()
    assert reservation.status == Reservation.Status.COLLECTED
    assert reservation.collected_at is not None
    assert reservation.listing.status == Listing.Status.COLLECTED


def test_other_donor_cannot_mark_collected(reservation):
    other = make_user("donor", "other@shop.co.uk", "Other Shop")

    with pytest.raises(NotAllowed):
        mark_collected(reservation, other)


def test_cannot_collect_after_deadline(reservation, donor):
    later = timezone.now() + timedelta(hours=4)

    with pytest.raises(ListingExpired):
        mark_collected(reservation, donor, now=later)


def test_cannot_collect_a_cancelled_reservation(reservation, donor):
    reservation.status = Reservation.Status.CANCELLED
    reservation.save()

    with pytest.raises(NotAllowed):
        mark_collected(reservation, donor)


def test_donor_sees_who_reserved_and_can_mark_collected(client, reservation, donor):
    client.force_login(donor)
    detail = client.get(reverse("listings:detail", args=[reservation.listing.pk]))
    assert b"St Anne" in detail.content

    client.post(reverse("reservations:collected", args=[reservation.pk]))

    reservation.refresh_from_db()
    assert reservation.status == Reservation.Status.COLLECTED
