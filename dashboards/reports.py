from listings.models import Listing


def donation_rows(date_from=None, date_to=None, category=""):
    """Listings for the admin report, filtered by the date they were listed and category."""
    rows = Listing.objects.select_related("donor").order_by("-created_at")
    if date_from:
        rows = rows.filter(created_at__date__gte=date_from)
    if date_to:
        rows = rows.filter(created_at__date__lte=date_to)
    if category in Listing.Category.values:
        rows = rows.filter(category=category)
    return rows
