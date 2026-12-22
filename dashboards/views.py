from django.db.models import Count
from django.http import HttpResponse
from django.shortcuts import render
from django.utils.dateparse import parse_date

from accounts.decorators import role_required
from accounts.models import User
from listings.models import Listing
from reservations.models import Reservation
from reservations.services import expire_overdue_listings

from .reports import donation_rows, totals, write_csv


@role_required(User.Role.DONOR)
def donor_dashboard(request):
    # No background worker, so catch up on expiry whenever a dashboard loads.
    expire_overdue_listings()

    listings = request.user.listings.order_by("collection_deadline")
    counts = dict(listings.values_list("status").annotate(total=Count("id")).order_by())

    context = {
        "active": listings.filter(status=Listing.Status.AVAILABLE),
        "booked": listings.filter(status=Listing.Status.RESERVED),
        "history": listings.filter(
            status__in=[Listing.Status.COLLECTED, Listing.Status.EXPIRED]
        ).order_by("-collection_deadline")[:10],
        "counts": {status: counts.get(status, 0) for status in Listing.Status.values},
    }
    return render(request, "dashboards/donor.html", context)


@role_required(User.Role.RECIPIENT)
def recipient_dashboard(request):
    expire_overdue_listings()

    reservations = request.user.reservations.select_related("listing", "listing__donor")
    context = {
        "upcoming": reservations.filter(status=Reservation.Status.ACTIVE).order_by(
            "listing__collection_deadline"
        ),
        "collected_count": reservations.filter(status=Reservation.Status.COLLECTED).count(),
        "past": reservations.exclude(status=Reservation.Status.ACTIVE).order_by("-created_at")[:10],
    }
    return render(request, "dashboards/recipient.html", context)


@role_required(User.Role.ADMIN)
def donation_report(request):
    filters = {
        "date_from": parse_date(request.GET.get("from", "")),
        "date_to": parse_date(request.GET.get("to", "")),
        "category": request.GET.get("category", ""),
    }
    rows = donation_rows(**filters)

    if request.GET.get("format") == "csv":
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = 'attachment; filename="foodbridge-donations.csv"'
        return write_csv(rows, response)

    context = {
        "rows": rows,
        "totals": totals(rows),
        "categories": Listing.Category.choices,
        "params": request.GET,
    }
    return render(request, "dashboards/report.html", context)
