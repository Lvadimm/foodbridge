from listings.models import Listing


def donation_rows():
    """Every listing with its donor, newest first. Used by the admin report."""
    return Listing.objects.select_related("donor").order_by("-created_at")
