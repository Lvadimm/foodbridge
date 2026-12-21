import pytest
from django.contrib.auth.models import AnonymousUser
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.test import RequestFactory

from accounts.decorators import role_required
from accounts.models import User

pytestmark = pytest.mark.django_db


@role_required(User.Role.DONOR)
def donor_only_view(request):
    return HttpResponse("ok")


def make_user(role, **extra):
    email = f"{role}@example.com"
    return User.objects.create_user(username=email, email=email, password="x", role=role, **extra)


def get(user):
    request = RequestFactory().get("/donor-only/")
    request.user = user
    return request


def test_donor_gets_in():
    response = donor_only_view(get(make_user(User.Role.DONOR)))

    assert response.status_code == 200


def test_recipient_is_blocked():
    with pytest.raises(PermissionDenied):
        donor_only_view(get(make_user(User.Role.RECIPIENT)))


def test_anonymous_user_is_sent_to_login():
    response = donor_only_view(get(AnonymousUser()))

    assert response.status_code == 302
    assert "/accounts/login/?next=/donor-only/" in response.url


def test_superuser_can_open_any_page():
    admin = make_user(User.Role.ADMIN, is_superuser=True)

    assert donor_only_view(get(admin)).status_code == 200


def test_several_roles_can_be_allowed():
    view = role_required(User.Role.DONOR, User.Role.RECIPIENT)(lambda request: HttpResponse("ok"))

    assert view(get(make_user(User.Role.RECIPIENT))).status_code == 200
