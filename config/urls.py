from django.contrib import admin
from django.urls import include, path

from core import views as core_views

urlpatterns = [
    path("", core_views.home, name="home"),
    path("accounts/", include("accounts.urls")),
    path("listings/", include("listings.urls")),
    path("reservations/", include("reservations.urls")),
    path("dashboard/", include("dashboards.urls")),
    path("admin/", admin.site.urls),
]
