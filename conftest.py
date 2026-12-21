from datetime import timedelta

import pytest
from django.utils import timezone

from accounts.models import User


def make_user(role, email, name):
    return User.objects.create_user(
        username=email, email=email, password="pass12345", role=role, organisation_name=name
    )


@pytest.fixture
def donor(db):
    return make_user(User.Role.DONOR, "orders@kirkstallbakery.co.uk", "Kirkstall Bakery")


@pytest.fixture
def recipient(db):
    return make_user(User.Role.RECIPIENT, "hi@stannes.org", "St Anne's Food Bank")


@pytest.fixture
def listing_data():
    deadline = timezone.localtime() + timedelta(hours=6)
    return {
        "title": "12 loaves sourdough",
        "category": "bakery",
        "quantity": 12,
        "unit": "items",
        "description": "Contains gluten",
        "pickup_address": "5 Commercial Road, Leeds",
        "postcode": "LS5 3BT",
        "collection_deadline": deadline.strftime("%Y-%m-%dT%H:%M"),
    }
