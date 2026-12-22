from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from listings.models import Listing
from reservations.services import reserve_listing

pytestmark = pytest.mark.django_db


def book(donor, recipient, title, hours):
    listing = Listing.objects.create(
        donor=donor,
        title=title,
        category=Listing.Category.PACKAGED,
        quantity=10,
        unit="tins",
        pickup_address="Unit 4, Kirkstall Rd",
        postcode="LS4 2AZ",
        collection_deadline=timezone.now() + timedelta(hours=hours),
    )
    return reserve_listing(listing, recipient, timezone.now())


def test_upcoming_collections_sorted_by_deadline(client, donor, recipient):
    book(donor, recipient, "Later", hours=8)
    book(donor, recipient, "Sooner", hours=2)
    client.force_login(recipient)

    response = client.get(reverse("dashboards:recipient"))

    titles = [r.listing.title for r in response.context["upcoming"]]
    assert titles == ["Sooner", "Later"]


def test_donor_cannot_open_recipient_dashboard(client, donor):
    client.force_login(donor)

    assert client.get(reverse("dashboards:recipient")).status_code == 403
