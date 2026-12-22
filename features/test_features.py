"""
Steps for the .feature files in this folder. They go through the real pages with
Django's test client, so each scenario checks what a user would see.
"""

from datetime import timedelta
from urllib.parse import parse_qsl

import pytest
from django.contrib.admin.helpers import ACTION_CHECKBOX_NAME
from django.urls import reverse
from django.utils import timezone
from django.utils.html import escape
from pytest_bdd import given, parsers, scenarios, then, when

from accounts.models import User
from conftest import make_user
from listings.models import Listing
from reservations.services import mark_collected, reserve_listing

pytestmark = pytest.mark.django_db

scenarios(".")

PASSWORD = "pass12345"  # the one make_user sets


@pytest.fixture
def page():
    """Holds the last response, so Then steps can check it."""
    return {}


def account(role, name):
    user = User.objects.filter(organisation_name=name).first()
    return user or make_user(role, f"{name.split()[0].lower()}@example.org", name)


def add_listing(donor, title, category="prepared", postcode="LS5 3BT"):
    return Listing.objects.create(
        donor=donor,
        title=title,
        category=category,
        quantity=5,
        unit="items",
        pickup_address="5 Commercial Road",
        postcode=postcode,
        collection_deadline=timezone.now() + timedelta(hours=6),
    )


def form_time(hours):
    return (timezone.localtime() + timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M")


def log_in(client, email, password=PASSWORD):
    data = {"email": email, "password": password}
    return client.post(reverse("accounts:login"), data, follow=True)


def titles(listings):
    return [listing.title for listing in listings]


# Accounts


@given("I am a visitor")
def visitor(client):
    client.logout()


@given(parsers.parse('the donor "{name}" has an account'))
def donor_account(name):
    account("donor", name)


@given(parsers.parse('I am logged in as the donor "{name}"'))
def logged_in_donor(client, name):
    client.force_login(account("donor", name))


@given(parsers.parse('I am logged in as the charity "{name}"'))
def logged_in_charity(client, name):
    client.force_login(account("recipient", name))


@given("I am logged in as an admin")
def logged_in_admin(client):
    client.force_login(User.objects.create_superuser("boss", "admin@example.org", PASSWORD))


@when(parsers.re(r'I register as a (?P<role>donor|recipient) called "(?P<name>.+)"'))
def register(client, role, name):
    data = {
        "organisation_name": name,
        "email": "new@example.org",
        "phone": "0113 496 0000",
        "postcode": "LS5 3BT",
        "password1": "crusty-loaf-42",
        "password2": "crusty-loaf-42",
    }
    client.post(reverse(f"accounts:register_{role}"), data)


@when("I log in with the account I just made")
def log_in_new_account(client, page):
    page["response"] = log_in(client, "new@example.org", "crusty-loaf-42")


@when("they log in with the wrong password")
def wrong_password(client, page):
    page["response"] = log_in(client, User.objects.get().email, "wrong")


@when(parsers.parse('"{name}" tries to log in'))
def try_to_log_in(client, page, name):
    client.logout()
    page["response"] = log_in(client, User.objects.get(organisation_name=name).email)


# Listings


@given(parsers.parse('I have listed "{title}"'))
def my_listing(client, title):
    add_listing(User.objects.get(role="donor"), title)


@given(parsers.parse('the donor "{name}" has listed "{title}"'))
def donor_has_listed(name, title):
    add_listing(account("donor", name), title)


@given("these listings are available")
def listings_table(datatable):
    header, *rows = datatable
    donor = account("donor", "Kirkstall Bakery")
    for row in rows:
        add_listing(donor, **dict(zip(header, row, strict=True)))


@given(parsers.parse('the deadline for "{title}" has passed'))
def deadline_passed(title):
    an_hour_ago = timezone.now() - timedelta(hours=1)
    Listing.objects.filter(title=title).update(collection_deadline=an_hour_ago)


@when("I open the new listing page")
def open_new_listing(client, page):
    page["response"] = client.get(reverse("listings:create"))


@when(parsers.parse('I list "{title}" for collection in {hours:d} hours'))
def list_food(client, page, listing_data, title, hours):
    data = {**listing_data, "title": title, "collection_deadline": form_time(hours)}
    page["response"] = client.post(reverse("listings:create"), data, follow=True)


@when(parsers.parse('I list "{title}" with a deadline that has already passed'))
def list_food_too_late(client, page, listing_data, title):
    list_food(client, page, listing_data, title, -1)


@when(parsers.parse('I rename "{title}" to "{new_title}"'))
def rename(client, page, listing_data, title, new_title):
    url = reverse("listings:edit", args=[Listing.objects.get(title=title).pk])
    page["response"] = client.post(url, {**listing_data, "title": new_title}, follow=True)


@when(parsers.parse('I withdraw "{title}"'))
def withdraw(client, title):
    client.post(reverse("listings:withdraw", args=[Listing.objects.get(title=title).pk]))


@when(parsers.parse('I search with "{query}"'))
def search(client, page, query):
    page["response"] = client.get(reverse("listings:list"), dict(parse_qsl(query)))


@then(parsers.parse('I only see "{results}"'))
def only_see(page, results):
    assert sorted(titles(page["response"].context["listings"])) == sorted(results.split(", "))


@then(parsers.parse('"{title}" is on the available food page'))
def on_available_page(client, title):
    assert title in titles(client.get(reverse("listings:list")).context["listings"])


@then(parsers.parse('"{title}" is not on the available food page'))
def not_on_available_page(client, title):
    assert title not in titles(client.get(reverse("listings:list")).context["listings"])


@then(parsers.parse('the listing is still called "{title}"'))
def still_called(title):
    assert Listing.objects.get().title == title


@then(parsers.parse('its status is "{status}"'))
@then(parsers.parse('the listing is "{status}"'))
def listing_status(client, status):
    listing = Listing.objects.get()
    assert listing.get_status_display() == status
    # The badge on the page has to say the same thing.
    detail = client.get(reverse("listings:detail", args=[listing.pk]))
    assert f">{status}</span>" in detail.content.decode()


@then(parsers.parse('the listing is not "{status}"'))
def listing_status_is_not(status):
    assert Listing.objects.get().get_status_display() != status


# Reservations


@given(parsers.parse('the charity "{name}" has reserved "{title}"'))
def charity_has_reserved(name, title):
    listing = Listing.objects.get(title=title)
    pickup = timezone.now() + timedelta(hours=1)
    return reserve_listing(listing, account("recipient", name), pickup)


@given(parsers.parse('"{title}" has been collected by "{name}"'))
def has_been_collected(title, name):
    reservation = charity_has_reserved(name, title)
    mark_collected(reservation, reservation.listing.donor)


@given(parsers.parse('I have reserved "{title}"'))
@when(parsers.parse('I reserve "{title}"'))
def reserve(client, page, title):
    url = reverse("reservations:reserve", args=[Listing.objects.get(title=title).pk])
    # The form only accepts times before the deadline, so go earlier if it has passed.
    hours = -2 if Listing.objects.get(title=title).collection_deadline < timezone.now() else 1
    page["response"] = client.post(url, {"pickup_time": form_time(hours)}, follow=True)


@when(parsers.parse('I cancel my reservation for "{title}"'))
def cancel(client, title):
    reservation = Listing.objects.get(title=title).active_reservation
    client.post(reverse("reservations:cancel", args=[reservation.pk]))


@when(parsers.parse('I mark "{title}" as collected'))
def collect(client, page, title):
    reservation = Listing.objects.get(title=title).active_reservation
    url = reverse("reservations:collected", args=[reservation.pk])
    page["response"] = client.post(url, follow=True)


@then(parsers.parse('the food is still booked for "{name}"'))
def booked_for(name):
    assert str(Listing.objects.get().active_reservation.recipient) == name


# Dashboards and admin


@when("I open my dashboard")
def open_dashboard(client, page):
    page["response"] = client.get(reverse("home"), follow=True)


@then(parsers.parse('"{title}" is under still available'))
def under_available(page, title):
    assert titles(page["response"].context["active"]) == [title]


@then(parsers.parse('"{title}" is under booked collections'))
def under_booked(page, title):
    assert titles(page["response"].context["booked"]) == [title]


def upcoming(client):
    reservations = client.get(reverse("dashboards:recipient")).context["upcoming"]
    return [reservation.listing.title for reservation in reservations]


@then(parsers.parse('"{title}" is in my upcoming pickups'))
def in_upcoming(client, title):
    assert title in upcoming(client)


@then(parsers.parse('"{title}" is not in my upcoming pickups'))
def not_in_upcoming(client, title):
    assert title not in upcoming(client)


@when("I open the donation report")
def open_report(client, page):
    page["response"] = client.get(reverse("dashboards:report"))


@when("I download the donation report")
def download_report(client, page):
    page["response"] = client.get(reverse("dashboards:report"), {"format": "csv"})


@when(parsers.parse('I suspend "{name}"'))
def suspend(client, name):
    user = User.objects.get(organisation_name=name)
    data = {"action": "suspend_accounts", ACTION_CHECKBOX_NAME: [user.pk]}
    client.post(reverse("admin:accounts_user_changelist"), data)


@then(parsers.parse('the report shows {total:d} listings, {count:d} of them "{status}"'))
def report_totals(page, total, count, status):
    totals = page["response"].context["totals"]
    by_status = {row["label"]: row["count"] for row in totals["by_status"]}
    assert totals["listings"] == total
    assert by_status[status] == count


@then(parsers.parse('the file lists "{first}" and "{second}"'))
def csv_lists(page, first, second):
    assert page["response"]["Content-Type"] == "text/csv"
    content = page["response"].content.decode()
    assert first in content
    assert second in content


# Messages


@then(parsers.parse('I see the "{text}"'))
@then(parsers.parse('I see the message "{text}"'))
def see_text(page, text):
    assert escape(text) in page["response"].content.decode()


@then("I am told I don't have access")
def no_access(page):
    assert page["response"].status_code == 403
