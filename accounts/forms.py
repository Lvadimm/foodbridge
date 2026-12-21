from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)


class SignUpForm(UserCreationForm):
    """Shared sign-up form. Subclasses set the role and the organisation label."""

    role = None
    organisation_name = forms.CharField(max_length=120)

    class Meta:
        model = User
        fields = ("organisation_name", "email", "phone", "postcode")

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        # Email is what people log in with, username is only kept because Django needs it.
        user.username = user.email
        user.role = self.role
        if commit:
            user.save()
        return user


class DonorSignUpForm(SignUpForm):
    role = User.Role.DONOR
    organisation_name = forms.CharField(label="Business name", max_length=120)


class RecipientSignUpForm(SignUpForm):
    role = User.Role.RECIPIENT
    organisation_name = forms.CharField(label="Organisation name", max_length=120)
