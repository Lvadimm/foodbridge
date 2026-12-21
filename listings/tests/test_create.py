import pytest
from django.urls import reverse

from listings.models import Listing

pytestmark = pytest.mark.django_db


def test_donor_can_create_listing(client, donor, listing_data):
    client.force_login(donor)
    response = client.post(reverse("listings:create"), listing_data)

    listing = Listing.objects.get()
    assert response.status_code == 302
    assert listing.donor == donor
    assert listing.status == Listing.Status.AVAILABLE


def test_recipient_cannot_create_listing(client, recipient, listing_data):
    client.force_login(recipient)
    response = client.post(reverse("listings:create"), listing_data)

    assert response.status_code == 403
    assert not Listing.objects.exists()


def test_anonymous_user_is_sent_to_login(client):
    response = client.get(reverse("listings:create"))

    assert response.status_code == 302
    assert reverse("accounts:login") in response.url


def test_quantity_is_required(client, donor, listing_data):
    client.force_login(donor)
    client.post(reverse("listings:create"), {**listing_data, "quantity": ""})

    assert not Listing.objects.exists()


def test_new_listing_shows_on_available_page(client, donor, listing_data):
    client.force_login(donor)
    client.post(reverse("listings:create"), listing_data)

    response = client.get(reverse("listings:list"))
    assert b"12 loaves sourdough" in response.content


def test_deadline_in_the_past_is_rejected(client, donor, listing_data):
    client.force_login(donor)
    data = {**listing_data, "collection_deadline": "2020-01-01T09:00"}
    response = client.post(reverse("listings:create"), data)

    assert b"must be in the future" in response.content
    assert not Listing.objects.exists()
