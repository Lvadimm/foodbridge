import pytest
from django.urls import reverse

from accounts.models import User

pytestmark = pytest.mark.django_db

VALID_DONOR = {
    "organisation_name": "Kirkstall Bakery",
    "email": "Orders@KirkstallBakery.co.uk",
    "phone": "0113 496 0000",
    "postcode": "LS5 3BT",
    "password1": "crusty-loaf-42",
    "password2": "crusty-loaf-42",
}


def test_donor_can_register(client):
    response = client.post(reverse("accounts:register_donor"), VALID_DONOR)

    assert response.status_code == 302
    user = User.objects.get(email="orders@kirkstallbakery.co.uk")
    assert user.role == User.Role.DONOR
    assert user.organisation_name == "Kirkstall Bakery"
    assert user.check_password("crusty-loaf-42")


def test_duplicate_email_is_rejected(client):
    client.post(reverse("accounts:register_donor"), VALID_DONOR)
    response = client.post(reverse("accounts:register_donor"), VALID_DONOR)

    assert response.status_code == 200
    assert b"already exists" in response.content
    assert User.objects.count() == 1


def test_passwords_must_match(client):
    data = {**VALID_DONOR, "password2": "something-else"}
    response = client.post(reverse("accounts:register_donor"), data)

    assert response.status_code == 200
    assert not User.objects.exists()


def test_new_donor_can_log_in_straight_away(client):
    client.post(reverse("accounts:register_donor"), VALID_DONOR)
    response = client.post(
        reverse("accounts:login"),
        {"email": "orders@kirkstallbakery.co.uk", "password": "crusty-loaf-42"},
    )

    assert response.status_code == 302
    assert "_auth_user_id" in client.session
