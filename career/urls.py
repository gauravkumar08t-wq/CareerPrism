from django.urls import path
from . import views

urlpatterns = [
    path("career-analysis/", views.career_analysis, name="career_analysis"),
]