from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from accounts.models import User
from dashboards.reports import donation_rows, totals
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


def test_filter_by_category(admin_user, donor):
    add_listing(donor, "Bread")
    add_listing(donor, "Milk", category=Listing.Category.DAIRY)

    rows = donation_rows(category="dairy")
    assert [row.title for row in rows] == ["Milk"]


def test_filter_by_date_range(admin_user, donor):
    old = add_listing(donor, "Old")
    Listing.objects.filter(pk=old.pk).update(created_at=timezone.now() - timedelta(days=10))
    add_listing(donor, "New")

    week_ago = (timezone.now() - timedelta(days=7)).date()
    rows = donation_rows(date_from=week_ago)
    assert [row.title for row in rows] == ["New"]


def test_totals_match_the_data(admin_user, donor):
    add_listing(donor, "Bread")
    add_listing(donor, "Rolls")
    add_listing(donor, "Milk", category=Listing.Category.DAIRY, status=Listing.Status.COLLECTED)

    result = totals(donation_rows())

    assert result["listings"] == 3
    by_status = {row["label"]: row for row in result["by_status"]}
    assert by_status["Available"]["count"] == 2
    assert by_status["Available"]["quantity"] == 10
    assert by_status["Collected"]["count"] == 1
    assert by_status["Expired"]["count"] == 0
    assert result["by_category"][0] == {"label": "Bakery", "count": 2, "quantity": 10}


def test_csv_export(client, admin_user, donor):
    add_listing(donor, "Bread")
    client.force_login(admin_user)

    response = client.get(reverse("dashboards:report"), {"format": "csv"})

    assert response["Content-Type"] == "text/csv"
    lines = response.content.decode().strip().splitlines()
    assert lines[0].startswith("Listed,Donor,Food")
    assert "Kirkstall Bakery,Bread,Bakery,5,items,Available" in lines[1]
