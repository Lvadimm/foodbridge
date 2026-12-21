import pytest
from django.urls import reverse

from accounts.models import User

pytestmark = pytest.mark.django_db


@pytest.fixture
def donor():
    return User.objects.create_user(
        username="donor@example.com",
        email="donor@example.com",
        password="pass12345",
        organisation_name="Test Bakery",
    )


def test_login_page_shows_form(client):
    response = client.get(reverse("accounts:login"))

    assert response.status_code == 200
    assert b"Log in" in response.content


def test_registered_user_can_log_in(client, donor):
    response = client.post(
        reverse("accounts:login"), {"email": "donor@example.com", "password": "pass12345"}
    )

    assert response.status_code == 302
    assert int(client.session["_auth_user_id"]) == donor.pk


def test_email_is_not_case_sensitive(client, donor):
    client.post(reverse("accounts:login"), {"email": "Donor@Example.com", "password": "pass12345"})

    assert int(client.session["_auth_user_id"]) == donor.pk


def test_wrong_password_shows_error(client, donor):
    response = client.post(
        reverse("accounts:login"), {"email": "donor@example.com", "password": "wrong"}
    )

    assert response.status_code == 200
    assert b"Email or password is incorrect" in response.content
    assert "_auth_user_id" not in client.session


def test_unknown_email_shows_same_error(client):
    response = client.post(
        reverse("accounts:login"), {"email": "nobody@example.com", "password": "pass12345"}
    )

    assert b"Email or password is incorrect" in response.content


def test_logout_needs_post(client, donor):
    client.force_login(donor)

    assert client.get(reverse("accounts:logout")).status_code == 405

    client.post(reverse("accounts:logout"))
    assert "_auth_user_id" not in client.session


def test_login_returns_to_the_page_that_asked_for_it(client, donor):
    response = client.post(
        reverse("accounts:login") + "?next=/listings/new/",
        {"email": "donor@example.com", "password": "pass12345", "next": "/listings/new/"},
    )

    assert response.url == "/listings/new/"


def test_login_ignores_next_pointing_to_another_site(client, donor):
    response = client.post(
        reverse("accounts:login"),
        {"email": "donor@example.com", "password": "pass12345", "next": "https://evil.example/"},
    )

    assert response.url == reverse("home")
