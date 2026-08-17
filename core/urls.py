from django.urls import path
from . import views

urlpatterns = [
    # Splash Screen
    path("", views.splash, name="splash"),

    # Home Page
    path("home/", views.index, name="index"),

    # Dashboard
    path("index2/", views.index2, name="index2"),

    path("about/", views.about, name="about"),
    path("privacy/", views.privacy, name="privacy"),
    path("terms/", views.terms, name="terms"),
]