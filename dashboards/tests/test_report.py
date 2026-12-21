from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from accounts.models import User
from listings.models import Listing

pytestmark = pytest.mark.django_db


@pytest.fixture
def admin_user():
    return User.objects.create_superuser("boss", "admin@foodbridge.test", "pass12345")


def add_listing(donor, title, category=Listing.Category.BAKERY, status=Listing.Status.AVAILABLE):
    return Listing.objects.create(
        donor=donor,
        title=title,
        category=category,
        quantity=5,
        unit="items",
        pickup_address="1 High St",
        postcode="LS1 1AA",
        collection_deadline=timezone.now() + timedelta(hours=4),
        status=status,
    )


def test_admin_sees_all_donations(client, admin_user, donor):
    add_listing(donor, "Bread")
    add_listing(donor, "Milk", category=Listing.Category.DAIRY)
    client.force_login(admin_user)

    response = client.get(reverse("dashboards:report"))

    assert b"Bread" in response.content
    assert b"Milk" in response.content


@pytest.mark.parametrize("who", ["donor", "recipient"])
def test_report_is_admin_only(client, who, request):
    client.force_login(request.getfixturevalue(who))

    assert client.get(reverse("dashboards:report")).status_code == 403
