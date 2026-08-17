from django.urls import path
from . import views

urlpatterns = [
    path("", views.portfolio_builder, name="portfolio_builder"),
    
    path(
    "generate-bio/",
    views.generate_bio,
    name="generate_bio",
    ),
    path(
    "generate-project-description/",
    views.generate_project_description,
    name="generate_project_description",
    ),
    path(
    "generate-achievement/",
    views.generate_achievement,
    name="generate_achievement",
    ),
    path(
    "generate-experience/",
    views.generate_experience,
    name="generate_experience",
    ),
    path(
    "new/",
    views.new_portfolio,
    name="new_portfolio",
    ),
    path(
    "generate-ai/",
    views.generate_ai_portfolio,
    name="generate_ai_portfolio",
    ),

    path(
    "download-pdf/",
    views.download_portfolio_pdf,
    name="download_portfolio_pdf",
),
]