from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from accounts.decorators import role_required
from accounts.models import User
from listings.models import Listing

from .forms import ReserveForm
from .models import Reservation
from .services import ReservationError, cancel_reservation, mark_collected, reserve_listing


@role_required(User.Role.RECIPIENT)
def reserve(request, listing_pk):
    listing = get_object_or_404(Listing, pk=listing_pk)
    form = ReserveForm(request.POST or None, listing=listing)

    if request.method == "POST" and form.is_valid():
        try:
            reserve_listing(listing, request.user, form.cleaned_data["pickup_time"])
        except ReservationError as error:
            messages.error(request, str(error))
            return redirect("listings:detail", pk=listing.pk)

        messages.success(
            request, f"Reserved. Please collect by {listing.collection_deadline:%H:%M %d %b}."
        )
        return redirect("reservations:mine")

    return render(request, "reservations/reserve.html", {"form": form, "listing": listing})


@role_required(User.Role.RECIPIENT)
def my_reservations(request):
    reservations = request.user.reservations.select_related("listing", "listing__donor")
    return render(request, "reservations/my_reservations.html", {"reservations": reservations})


@role_required(User.Role.RECIPIENT)
def cancel(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk, recipient=request.user)

    if request.method == "POST":
        try:
            cancel_reservation(reservation, request.user)
        except ReservationError as error:
            messages.error(request, str(error))
        else:
            messages.success(
                request, "Reservation cancelled. The food is available to others again."
            )
        return redirect("reservations:mine")

    return render(request, "reservations/confirm_cancel.html", {"reservation": reservation})


@require_POST
@role_required(User.Role.DONOR)
def collected(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk, listing__donor=request.user)
    try:
        mark_collected(reservation, request.user)
    except ReservationError as error:
        messages.error(request, str(error))
    else:
        messages.success(request, "Marked as collected. Thank you for donating!")
    return redirect("listings:detail", pk=reservation.listing_id)
