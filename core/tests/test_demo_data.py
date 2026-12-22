import pytest
from django.core.management import call_command

from accounts.models import User
from listings.models import Listing

pytestmark = pytest.mark.django_db


def test_loads_demo_accounts_and_listings():
    call_command("load_demo_data")

    assert User.objects.filter(role=User.Role.DONOR).count() == 3
    assert User.objects.filter(role=User.Role.RECIPIENT).count() == 3
    assert User.objects.get(email="vadim@demo.test").is_superuser
    assert Listing.objects.count() == 11
    assert Listing.objects.filter(status=Listing.Status.RESERVED).count() == 2
    assert Listing.objects.filter(status=Listing.Status.COLLECTED).count() == 1


def test_running_twice_does_not_duplicate(capsys):
    call_command("load_demo_data")
    call_command("load_demo_data")

    assert Listing.objects.count() == 11
    assert "already loaded" in capsys.readouterr().out


def test_team_members_have_the_demo_logins():
    call_command("load_demo_data")

    assert User.objects.get(email="vasile@demo.test").role == User.Role.DONOR
    assert User.objects.get(email="bogdan@demo.test").role == User.Role.RECIPIENT
    assert User.objects.get(email="alin@demo.test").role == User.Role.RECIPIENT


def test_old_logins_are_renamed_not_duplicated():
    call_command("load_demo_data")
    User.objects.filter(email="vasile@demo.test").update(
        email="kirkstall@demo.test", username="kirkstall@demo.test"
    )

    call_command("load_demo_data")

    assert not User.objects.filter(email="kirkstall@demo.test").exists()
    vasile = User.objects.get(email="vasile@demo.test")
    assert vasile.organisation_name == "Kirkstall Bakery"
    assert vasile.check_password("foodbridge-demo")
    assert User.objects.filter(role=User.Role.DONOR).count() == 3
