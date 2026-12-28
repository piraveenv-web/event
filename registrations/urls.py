from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("success/", views.success, name="success"),
    path("registrations/", views.registrations_list, name="registrations_list"),
]
