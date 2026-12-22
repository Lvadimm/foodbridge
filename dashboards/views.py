from django.db.models import Count
from django.shortcuts import render

from accounts.decorators import role_required
from accounts.models import User
from listings.models import Listing
from reservations.services import expire_overdue_listings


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
