from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from listings.models import Listing
from reservations.models import Reservation
from reservations.services import NotAllowed, reserve_listing

pytestmark = pytest.mark.django_db


@pytest.fixture
def listing(donor):
    return Listing.objects.create(
        donor=donor,
        title="12 loaves sourdough",
        category=Listing.Category.BAKERY,
        quantity=12,
        unit="items",
        pickup_address="5 Commercial Road",
        postcode="LS5 3BT",
        collection_deadline=timezone.now() + timedelta(hours=6),
    )


def in_hours(hours):
    return timezone.now() + timedelta(hours=hours)


def test_reserving_marks_listing_reserved(listing, recipient):
    reservation = reserve_listing(listing, recipient, in_hours(2))

    listing.refresh_from_db()
    assert listing.status == Listing.Status.RESERVED
    assert reservation.status == Reservation.Status.ACTIVE
    assert reservation.recipient == recipient


def test_donor_cannot_reserve(listing, donor):
    with pytest.raises(NotAllowed):
        reserve_listing(listing, donor, in_hours(2))


def test_recipient_can_reserve_through_the_page(client, listing, recipient):
    client.force_login(recipient)
    pickup = timezone.localtime(in_hours(2)).strftime("%Y-%m-%dT%H:%M")
    response = client.post(
        reverse("reservations:reserve", args=[listing.pk]), {"pickup_time": pickup}
    )

    assert response.status_code == 302
    assert Reservation.objects.filter(listing=listing, recipient=recipient).exists()


def test_pickup_after_deadline_is_rejected(client, listing, recipient):
    client.force_login(recipient)
    pickup = timezone.localtime(in_hours(10)).strftime("%Y-%m-%dT%H:%M")
    response = client.post(
        reverse("reservations:reserve", args=[listing.pk]), {"pickup_time": pickup}
    )

    assert b"before the collection deadline" in response.content
    assert not Reservation.objects.exists()


def test_my_reservations_lists_bookings(client, listing, recipient):
    reserve_listing(listing, recipient, in_hours(2))
    client.force_login(recipient)

    response = client.get(reverse("reservations:mine"))
    assert b"12 loaves sourdough" in response.content
