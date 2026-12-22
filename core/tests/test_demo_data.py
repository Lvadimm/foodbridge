import pytest
from django.core.management import call_command

from accounts.models import User
from listings.models import Listing

pytestmark = pytest.mark.django_db


def test_loads_demo_accounts_and_listings():
    call_command("load_demo_data")

    assert User.objects.filter(role=User.Role.DONOR).count() == 3
    assert User.objects.filter(role=User.Role.RECIPIENT).count() == 3
    assert User.objects.get(email="admin@demo.test").is_superuser
    assert Listing.objects.count() == 11
    assert Listing.objects.filter(status=Listing.Status.RESERVED).count() == 2
    assert Listing.objects.filter(status=Listing.Status.COLLECTED).count() == 1


def test_running_twice_does_not_duplicate(capsys):
    call_command("load_demo_data")
    call_command("load_demo_data")

    assert Listing.objects.count() == 11
    assert "already loaded" in capsys.readouterr().out
