from django.shortcuts import redirect, render

from accounts.models import User
from listings.filters import available_listings
from listings.models import Listing


def home(request):
    # Logged-in users land on their own dashboard instead of the welcome page.
    if request.user.is_authenticated:
        if request.user.is_donor:
            return redirect("dashboards:donor")
        if request.user.is_recipient:
            return redirect("dashboards:recipient")
        if request.user.role == User.Role.ADMIN:
            return redirect("dashboards:report")

    available = available_listings()
    context = {
        "latest": available[:3],
        "stats": {
            "available": available.count(),
            "collected": Listing.objects.filter(status=Listing.Status.COLLECTED).count(),
            "donors": User.objects.filter(role=User.Role.DONOR, is_active=True).count(),
            "charities": User.objects.filter(role=User.Role.RECIPIENT, is_active=True).count(),
        },
    }
    return render(request, "core/home.html", context)
