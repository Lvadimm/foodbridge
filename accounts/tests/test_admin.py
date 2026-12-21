import pytest
from django.contrib.admin.sites import site
from django.test import RequestFactory
from django.urls import reverse

from accounts.admin import FoodBridgeUserAdmin
from accounts.models import User

pytestmark = pytest.mark.django_db


@pytest.fixture
def admin_user():
    return User.objects.create_superuser("boss", "admin@foodbridge.test", "pass12345")


def run_action(action, admin_user, queryset):
    request = RequestFactory().post("/")
    request.user = admin_user
    model_admin = FoodBridgeUserAdmin(User, site)
    model_admin.message_user = lambda *args, **kwargs: None  # no message storage in tests
    getattr(model_admin, action)(request, queryset)


def test_superuser_gets_admin_role(admin_user):
    assert admin_user.role == User.Role.ADMIN


def test_suspend_and_reactivate(admin_user, donor):
    run_action("suspend_accounts", admin_user, User.objects.filter(pk=donor.pk))
    donor.refresh_from_db()
    assert not donor.is_active

    run_action("reactivate_accounts", admin_user, User.objects.filter(pk=donor.pk))
    donor.refresh_from_db()
    assert donor.is_active


def test_admin_cannot_suspend_themselves(admin_user):
    run_action("suspend_accounts", admin_user, User.objects.all())

    admin_user.refresh_from_db()
    assert admin_user.is_active


def test_suspended_user_cannot_log_in_and_is_told_why(client, donor):
    donor.is_active = False
    donor.save()

    response = client.post(
        reverse("accounts:login"), {"email": donor.email, "password": "pass12345"}
    )

    assert b"suspended" in response.content
    assert "_auth_user_id" not in client.session


def test_suspended_message_needs_the_right_password(client, donor):
    donor.is_active = False
    donor.save()

    response = client.post(reverse("accounts:login"), {"email": donor.email, "password": "nope"})

    assert b"suspended" not in response.content


def test_admin_can_see_users_and_listings(client, admin_user):
    client.force_login(admin_user)

    assert client.get(reverse("admin:accounts_user_changelist")).status_code == 200
    assert client.get(reverse("admin:listings_listing_changelist")).status_code == 200
