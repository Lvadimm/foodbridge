from datetime import timedelta

from django.urls import reverse
from django.utils import timezone

from accounts.models import User
from listings.models import Listing


def test_home_page_loads(client, db):
    response = client.get(reverse("home"))

    assert response.status_code == 200
    assert b"FoodBridge" in response.content


def test_donor_is_sent_to_their_dashboard(client, donor):
    client.force_login(donor)

    assert client.get(reverse("home")).url == reverse("dashboards:donor")


def test_recipient_is_sent_to_their_dashboard(client, recipient):
    client.force_login(recipient)

    assert client.get(reverse("home")).url == reverse("dashboards:recipient")


def test_admin_is_sent_to_the_report(client, db):
    admin = User.objects.create_user(username="admin", email="admin@x.test", role="admin")
    client.force_login(admin)

    assert client.get(reverse("home")).url == reverse("dashboards:report")


def test_home_shows_live_numbers(client, listing_data, donor):
    listing_data["collection_deadline"] = timezone.now() + timedelta(hours=6)
    Listing.objects.create(donor=donor, **listing_data)

    response = client.get(reverse("home"))

    assert response.context["stats"]["available"] == 1
    assert response.context["stats"]["donors"] == 1
    assert list(response.context["latest"])[0].title == listing_data["title"]
