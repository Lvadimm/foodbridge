import csv

from django.db.models import Count, Sum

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


def totals(rows):
    """Number of listings and total quantity, by status and by category."""
    by_status = {
        row["status"]: row
        for row in rows.order_by()
        .values("status")
        .annotate(count=Count("id"), quantity=Sum("quantity"))
    }
    by_category = (
        rows.order_by().values("category").annotate(count=Count("id"), quantity=Sum("quantity"))
    )
    labels = dict(Listing.Category.choices)
    return {
        "listings": rows.count(),
        "by_status": [
            {
                "label": label,
                "count": by_status.get(value, {}).get("count", 0),
                "quantity": by_status.get(value, {}).get("quantity") or 0,
            }
            for value, label in Listing.Status.choices
        ],
        "by_category": sorted(
            (
                {
                    "label": labels[row["category"]],
                    "count": row["count"],
                    "quantity": row["quantity"],
                }
                for row in by_category
            ),
            key=lambda row: -row["count"],
        ),
    }


def write_csv(rows, response):
    writer = csv.writer(response)
    writer.writerow(["Listed", "Donor", "Food", "Category", "Quantity", "Unit", "Status"])
    for listing in rows:
        writer.writerow(
            [
                listing.created_at.date().isoformat(),
                str(listing.donor),
                listing.title,
                listing.get_category_display(),
                listing.quantity,
                listing.unit,
                listing.get_status_display(),
            ]
        )
    return response
