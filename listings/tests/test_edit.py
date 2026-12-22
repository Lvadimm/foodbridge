from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from conftest import make_user
from listings.models import Listing

pytestmark = pytest.mark.django_db


@pytest.fixture
def listing(donor):
    return Listing.objects.create(
        donor=donor,
        title="Veg box",
        category=Listing.Category.FRUIT_VEG,
        quantity=4,
        unit="crates",
        pickup_address="1 Market St",
        postcode="LS1 6AA",
        collection_deadline=timezone.now() + timedelta(hours=4),
    )


def test_owner_can_edit_available_listing(client, donor, listing, listing_data):
    client.force_login(donor)
    client.post(reverse("listings:edit", args=[listing.pk]), {**listing_data, "title": "Veg boxes"})

    listing.refresh_from_db()
    assert listing.title == "Veg boxes"


def test_other_donor_cannot_edit(client, listing, listing_data):
    other = make_user("donor", "other@example.com", "Other Shop")
    client.force_login(other)
    response = client.post(reverse("listings:edit", args=[listing.pk]), listing_data)

    assert response.status_code == 404


def test_reserved_listing_cannot_be_edited(client, donor, listing, listing_data):
    listing.status = Listing.Status.RESERVED
    listing.save()
    client.force_login(donor)
    client.post(reverse("listings:edit", args=[listing.pk]), {**listing_data, "title": "Changed"})

    listing.refresh_from_db()
    assert listing.title == "Veg box"


def test_owner_can_withdraw_available_listing(client, donor, listing):
    client.force_login(donor)
    client.post(reverse("listings:withdraw", args=[listing.pk]))

    assert not Listing.objects.exists()


def test_reserved_listing_cannot_be_withdrawn(client, donor, listing):
    listing.status = Listing.Status.RESERVED
    listing.save()
    client.force_login(donor)
    client.post(reverse("listings:withdraw", args=[listing.pk]))

    assert Listing.objects.exists()
