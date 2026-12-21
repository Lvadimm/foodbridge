from django.urls import reverse


def test_home_page_loads(client):
    response = client.get(reverse("home"))

    assert response.status_code == 200
    assert b"FoodBridge" in response.content


def test_donor_is_sent_to_their_dashboard(client, donor):
    client.force_login(donor)

    assert client.get(reverse("home")).url == reverse("dashboards:donor")


def test_recipient_is_sent_to_their_dashboard(client, recipient):
    client.force_login(recipient)

    assert client.get(reverse("home")).url == reverse("dashboards:recipient")
