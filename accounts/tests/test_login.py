import pytest
from django.urls import reverse

from accounts.views import TEST_USER

# Sessions are stored in the database, so these tests need it.
pytestmark = pytest.mark.django_db


def test_login_page_shows_form(client):
    response = client.get(reverse("accounts:login"))

    assert response.status_code == 200
    assert b"Log in" in response.content


def test_correct_details_log_the_user_in(client):
    response = client.post(
        reverse("accounts:login"),
        {"email": TEST_USER["email"], "password": TEST_USER["password"]},
    )

    assert response.status_code == 302
    assert client.session["user_role"] == "donor"


def test_wrong_password_shows_error(client):
    response = client.post(
        reverse("accounts:login"),
        {"email": TEST_USER["email"], "password": "wrong"},
    )

    assert response.status_code == 200
    assert b"Email or password is incorrect" in response.content
    assert "user_role" not in client.session


def test_logout_clears_session(client):
    client.post(
        reverse("accounts:login"),
        {"email": TEST_USER["email"], "password": TEST_USER["password"]},
    )
    client.get(reverse("accounts:logout"))

    assert "user_role" not in client.session
