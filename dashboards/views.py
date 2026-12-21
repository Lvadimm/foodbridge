from django.shortcuts import render

from accounts.decorators import role_required
from accounts.models import User


@role_required(User.Role.DONOR)
def donor_dashboard(request):
    listings = request.user.listings.order_by("collection_deadline")
    return render(request, "dashboards/donor.html", {"listings": listings})
