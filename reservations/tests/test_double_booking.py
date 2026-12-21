from datetime import timedelta

import pytest
from django.db import IntegrityError
from django.urls import reverse
from django.utils import timezone

from conftest import make_user
from listings.models import Listing
from reservations.models import Reservation
from reservations.services import AlreadyReserved, reserve_listing

pytestmark = pytest.mark.django_db


@pytest.fixture
def listing(donor):
    return Listing.objects.create(
        donor=donor,
        title="20 portions chilli",
        category=Listing.Category.PREPARED,
        quantity=20,
        unit="portions",
        pickup_address="Hope Cafe, 3 Bridge St",
        postcode="LS2 7EY",
        collection_deadline=timezone.now() + timedelta(hours=5),
    )


@pytest.fixture
def second_recipient():
    return make_user("recipient", "team@hopekitchen.org", "Hope Kitchen")


def pickup():
    return timezone.now() + timedelta(hours=1)


def test_second_reservation_is_refused(listing, recipient, second_recipient):
    reserve_listing(listing, recipient, pickup())

    with pytest.raises(AlreadyReserved):
        reserve_listing(listing, second_recipient, pickup())

    assert Reservation.objects.filter(listing=listing).count() == 1


def test_refused_even_with_a_stale_listing_object(listing, recipient, second_recipient):
    # Two people open the page at the same time, so both hold an "available" copy.
    stale_copy = Listing.objects.get(pk=listing.pk)
    reserve_listing(listing, recipient, pickup())

    with pytest.raises(AlreadyReserved):
        reserve_listing(stale_copy, second_recipient, pickup())


def test_database_allows_only_one_active_reservation(listing, recipient, second_recipient):
    Reservation.objects.create(listing=listing, recipient=recipient, pickup_time=pickup())

    with pytest.raises(IntegrityError):
        Reservation.objects.create(
            listing=listing, recipient=second_recipient, pickup_time=pickup()
        )


def test_listing_can_be_reserved_again_after_cancel(listing, recipient, second_recipient):
    first = reserve_listing(listing, recipient, pickup())
    first.status = Reservation.Status.CANCELLED
    first.save()
    listing.status = Listing.Status.AVAILABLE
    listing.save()

    reserve_listing(listing, second_recipient, pickup())

    assert Reservation.objects.filter(status=Reservation.Status.ACTIVE).count() == 1


def test_page_shows_message_when_already_reserved(client, listing, recipient, second_recipient):
    reserve_listing(listing, recipient, pickup())
    client.force_login(second_recipient)
    when = timezone.localtime(pickup()).strftime("%Y-%m-%dT%H:%M")

    response = client.post(
        reverse("reservations:reserve", args=[listing.pk]), {"pickup_time": when}, follow=True
    )

    assert b"already been reserved" in response.content
