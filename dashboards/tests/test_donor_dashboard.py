from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from conftest import make_user
from listings.models import Listing

pytestmark = pytest.mark.django_db


def add_listing(donor, title, status=Listing.Status.AVAILABLE, hours=4):
    return Listing.objects.create(
        donor=donor,
        title=title,
        category=Listing.Category.BAKERY,
        quantity=5,
        unit="items",
        pickup_address="1 High St",
        postcode="LS1 1AA",
        collection_deadline=timezone.now() + timedelta(hours=hours),
        status=status,
    )


def test_donor_sees_only_their_own_listings(client, donor):
    add_listing(donor, "My bread")
    add_listing(make_user("donor", "x@shop.co.uk", "Other"), "Their bread")
    client.force_login(donor)

    response = client.get(reverse("dashboards:donor"))

    assert b"My bread" in response.content
    assert b"Their bread" not in response.content


def test_recipient_cannot_open_donor_dashboard(client, recipient):
    client.force_login(recipient)

    assert client.get(reverse("dashboards:donor")).status_code == 403


def test_counts_by_status(client, donor):
    add_listing(donor, "A")
    add_listing(donor, "B")
    add_listing(donor, "C", status=Listing.Status.COLLECTED)
    client.force_login(donor)

    response = client.get(reverse("dashboards:donor"))

    assert response.context["counts"] == {
        "available": 2,
        "reserved": 0,
        "collected": 1,
        "expired": 0,
    }


def test_dashboard_expires_overdue_listings(client, donor):
    old = add_listing(donor, "Old soup", hours=-1)
    client.force_login(donor)

    client.get(reverse("dashboards:donor"))

    old.refresh_from_db()
    assert old.status == Listing.Status.EXPIRED
