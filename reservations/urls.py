from django.urls import path

from . import views

app_name = "reservations"

urlpatterns = [
    path("", views.my_reservations, name="mine"),
    path("reserve/<int:listing_pk>/", views.reserve, name="reserve"),
    path("<int:pk>/cancel/", views.cancel, name="cancel"),
]
