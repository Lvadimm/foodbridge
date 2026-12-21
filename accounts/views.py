from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import DonorSignUpForm, LoginForm, RecipientSignUpForm
from .models import User


def login_view(request):
    form = LoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = authenticate(
            request,
            email=form.cleaned_data["email"],
            password=form.cleaned_data["password"],
        )
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user}.")
            return redirect(_safe_next_url(request) or "home")

        if _is_suspended(form.cleaned_data["email"], form.cleaned_data["password"]):
            form.add_error(None, "This account has been suspended. Please contact FoodBridge.")
        else:
            form.add_error(None, "Email or password is incorrect.")

    return render(request, "accounts/login.html", {"form": form})


def _is_suspended(email, password):
    """True only for a correct password on a deactivated account."""
    user = User.objects.filter(email__iexact=email, is_active=False).first()
    return user is not None and user.check_password(password)


def _safe_next_url(request):
    """Return ?next= only if it points back to this site."""
    next_url = request.POST.get("next") or request.GET.get("next")
    if next_url and url_has_allowed_host_and_scheme(
        next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
    ):
        return next_url
    return None


@require_POST
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("home")


def register(request):
    return render(request, "accounts/register_choice.html")


def _register(request, form_class, title):
    form = form_class(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your account has been created. You can now log in.")
        return redirect("accounts:login")

    return render(request, "accounts/register.html", {"form": form, "title": title})


def register_donor(request):
    return _register(request, DonorSignUpForm, "Register as a food donor")


def register_recipient(request):
    return _register(request, RecipientSignUpForm, "Register as a recipient organisation")
