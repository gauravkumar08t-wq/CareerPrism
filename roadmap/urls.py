from django.urls import path
from . import views

urlpatterns = [
    path("", views.roadmap_generator, name="roadmap_generator"),
    path("complete/<int:progress_id>/",views.complete_step,name="complete_step"),
    path(
    "export-roadmap/",
    views.export_roadmap_pdf,
    name="export_roadmap_pdf",
),
path(
    "certificate/",
    views.download_certificate,
    name="download_certificate"
),
]