from datetime import timedelta

import pytest
from django.utils import timezone

from core.templatetags.foodbridge import icon, is_soon, status_badge, time_left
from listings.models import Listing


@pytest.mark.parametrize(
    "status, colour",
    [
        (Listing.Status.AVAILABLE, "success"),
        (Listing.Status.RESERVED, "warning"),
        (Listing.Status.COLLECTED, "secondary"),
        (Listing.Status.EXPIRED, "danger"),
    ],
)
def test_each_status_gets_its_colour(status, colour):
    html = status_badge(Listing(status=status))

    assert f"text-bg-{colour}" in html
    assert status.label in html


def test_icon_is_inlined_with_class():
    html = icon("clock")

    assert html.startswith('<svg class="icon"')
    assert 'fill="currentColor"' in html


def test_unknown_icon_is_an_error():
    with pytest.raises(ValueError):
        icon("no-such-icon")


@pytest.mark.parametrize(
    "delta, text",
    [
        (timedelta(minutes=30, seconds=30), "30 min left"),
        (timedelta(hours=3, minutes=10), "3h left"),
        (timedelta(days=2, hours=1), "2 days left"),
        (timedelta(days=1, hours=1), "1 day left"),
        (timedelta(minutes=-5), "Deadline passed"),
    ],
)
def test_time_left(delta, text):
    assert time_left(timezone.now() + delta) == text


def test_is_soon_under_six_hours():
    assert is_soon(timezone.now() + timedelta(hours=2))
    assert not is_soon(timezone.now() + timedelta(hours=8))
