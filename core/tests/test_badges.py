import pytest

from core.templatetags.foodbridge import status_badge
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
