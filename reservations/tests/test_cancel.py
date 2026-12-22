from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from conftest import make_user
from listings.models import Listing
from reservations.models import Reservation
from reservations.services import NotAllowed, cancel_reservation, reserve_listing

pytestmark = pytest.mark.django_db


@pytest.fixture
def reservation(donor, recipient):
    listing = Listing.objects.create(
        donor=donor,
        title="Veg box",
        category=Listing.Category.FRUIT_VEG,
        quantity=3,
        unit="crates",
        pickup_address="1 Market St",
        postcode="LS1 6AA",
        collection_deadline=timezone.now() + timedelta(hours=6),
    )
    return reserve_listing(listing, recipient, timezone.now() + timedelta(hours=2))


def test_cancelling_frees_the_listing(reservation, recipient):
    cancel_reservation(reservation, recipient)

    reservation.refresh_from_db()
    assert reservation.status == Reservation.Status.CANCELLED
    assert reservation.cancelled_at is not None
    assert reservation.listing.status == Listing.Status.AVAILABLE


def test_cannot_cancel_someone_elses_reservation(reservation):
    other = make_user("recipient", "other@charity.org", "Hope Kitchen")

    with pytest.raises(NotAllowed):
        cancel_reservation(reservation, other)


def test_cannot_cancel_twice(reservation, recipient):
    cancel_reservation(reservation, recipient)

    with pytest.raises(NotAllowed):
        cancel_reservation(reservation, recipient)


def test_cancel_through_the_page(client, reservation, recipient):
    client.force_login(recipient)
    client.post(reverse("reservations:cancel", args=[reservation.pk]))

    reservation.refresh_from_db()
    assert reservation.status == Reservation.Status.CANCELLED
