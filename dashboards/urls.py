from django.urls import path

from . import views

app_name = "dashboards"

urlpatterns = [
    path("donor/", views.donor_dashboard, name="donor"),
]
