from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from listings.filters import available_listings, search_listings
from listings.models import Listing

pytestmark = pytest.mark.django_db


@pytest.fixture
def make_listing(donor):
    def _make(title, postcode="LS6 1AB", hours=5, status=Listing.Status.AVAILABLE, **extra):
        return Listing.objects.create(
            donor=donor,
            title=title,
            category=extra.pop("category", Listing.Category.BAKERY),
            quantity=1,
            unit="items",
            pickup_address="1 Test St",
            postcode=postcode,
            collection_deadline=timezone.now() + timedelta(hours=hours),
            status=status,
            **extra,
        )

    return _make


def test_only_available_unexpired_listings_are_shown(make_listing):
    make_listing("Bread")
    make_listing("Old milk", hours=-1)
    make_listing("Taken soup", status=Listing.Status.RESERVED)

    titles = [listing.title for listing in available_listings()]
    assert titles == ["Bread"]


def test_keyword_matches_title_or_description(make_listing):
    make_listing("Sourdough loaves")
    make_listing("Mixed box", description="Some sourdough and rolls")
    make_listing("Apples")

    results = search_listings(available_listings(), keyword="SOURDOUGH")
    assert results.count() == 2


def test_area_matches_start_of_postcode(make_listing):
    make_listing("Near", postcode="LS6 2AB")
    make_listing("Far", postcode="M1 1AA")

    results = search_listings(available_listings(), area="ls6")
    assert [listing.title for listing in results] == ["Near"]


def test_search_page_uses_query_string(client, make_listing):
    make_listing("Sourdough")
    make_listing("Apples")

    response = client.get(reverse("listings:list"), {"q": "apple"})
    assert b"Apples" in response.content
    assert b"Sourdough" not in response.content


def test_filter_by_category(make_listing):
    make_listing("Bread", category=Listing.Category.BAKERY)
    make_listing("Milk", category=Listing.Category.DAIRY)

    results = search_listings(available_listings(), category="dairy")
    assert [listing.title for listing in results] == ["Milk"]


def test_unknown_category_is_ignored(make_listing):
    make_listing("Bread")

    assert search_listings(available_listings(), category="nonsense").count() == 1


def test_filter_by_deadline(make_listing):
    make_listing("Today", hours=1)
    make_listing("Next week", hours=24 * 7)

    tomorrow = (timezone.localtime() + timedelta(days=1)).date()
    results = search_listings(available_listings(), deadline_before=tomorrow)
    assert [listing.title for listing in results] == ["Today"]


def test_filters_combine_with_search(client, make_listing):
    make_listing("Sourdough", category=Listing.Category.BAKERY)
    make_listing("Sourdough starter kit", category=Listing.Category.PACKAGED)

    response = client.get(reverse("listings:list"), {"q": "sourdough", "category": "bakery"})
    assert b"Sourdough</a>" in response.content
    assert b"starter kit" not in response.content
