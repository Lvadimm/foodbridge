from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .forms import DonorSignUpForm, LoginForm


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
            return redirect("home")

        form.add_error(None, "Email or password is incorrect.")

    return render(request, "accounts/login.html", {"form": form})


@require_POST
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("home")


def register_donor(request):
    form = DonorSignUpForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your donor account has been created. You can now log in.")
        return redirect("accounts:login")

    return render(request, "accounts/register.html", {"form": form, "title": "Register as a donor"})
