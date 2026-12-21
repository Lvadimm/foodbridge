from django.shortcuts import redirect, render


def home(request):
    # Logged-in users land on their own dashboard instead of the welcome page.
    if request.user.is_authenticated:
        if request.user.is_donor:
            return redirect("dashboards:donor")
        if request.user.is_recipient:
            return redirect("dashboards:recipient")
    return render(request, "core/home.html")
