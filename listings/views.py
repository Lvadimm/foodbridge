from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import role_required
from accounts.models import User

from .forms import ListingForm
from .models import Listing


def listing_list(request):
    listings = Listing.objects.filter(status=Listing.Status.AVAILABLE).select_related("donor")
    return render(request, "listings/listing_list.html", {"listings": listings})


def listing_detail(request, pk):
    listing = get_object_or_404(Listing.objects.select_related("donor"), pk=pk)
    return render(request, "listings/listing_detail.html", {"listing": listing})


@role_required(User.Role.DONOR)
def listing_create(request):
    form = ListingForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        listing = form.save(commit=False)
        listing.donor = request.user
        listing.save()
        messages.success(request, "Your listing is live.")
        return redirect("listings:detail", pk=listing.pk)

    return render(request, "listings/listing_form.html", {"form": form, "title": "New listing"})
