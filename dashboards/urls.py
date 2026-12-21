from django.urls import path

from . import views

app_name = "dashboards"

urlpatterns = [
    path("donor/", views.donor_dashboard, name="donor"),
    path("recipient/", views.recipient_dashboard, name="recipient"),
    path("reports/", views.donation_report, name="report"),
]
