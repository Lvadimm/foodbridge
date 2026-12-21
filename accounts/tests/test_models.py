import pytest

from accounts.models import User


@pytest.mark.django_db
def test_new_user_defaults_to_donor():
    user = User.objects.create_user(
        username="bakery", email="shop@example.com", password="pass12345"
    )

    assert user.role == User.Role.DONOR
    assert user.is_donor
    assert not user.is_recipient


@pytest.mark.django_db
def test_str_prefers_organisation_name():
    user = User.objects.create_user(
        username="stannes",
        email="hello@stannes.org",
        password="pass12345",
        role=User.Role.RECIPIENT,
        organisation_name="St Anne's Food Bank",
    )

    assert str(user) == "St Anne's Food Bank"
