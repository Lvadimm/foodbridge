from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import LoginForm

# Temporary: one hard-coded account so the login page can be built and tested
# before registration is ready. Replaced by real users in the database next.
TEST_USER = {
    "email": "donor@foodbridge.test",
    "password": "letmein123",
    "name": "Test Bakery",
    "role": "donor",
}


def login_view(request):
    form = LoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        email = form.cleaned_data["email"]
        password = form.cleaned_data["password"]

        if email == TEST_USER["email"] and password == TEST_USER["password"]:
            request.session["user_name"] = TEST_USER["name"]
            request.session["user_role"] = TEST_USER["role"]
            messages.success(request, f"Welcome back, {TEST_USER['name']}.")
            return redirect("home")

        form.add_error(None, "Email or password is incorrect.")

    return render(request, "accounts/login.html", {"form": form})


def logout_view(request):
    request.session.flush()
    return redirect("home")
