from django.urls import path
from . import views

urlpatterns = [
    path("", views.interview_practice, name="interview_practice"),
    path("generate-question/",views.generate_question,name="generate_question"),
    path("review-answer/",views.review_answer,name="review_answer"),
    path("start-interview/", views.start_interview, name="start_interview"),
    path( "save-answer/", views.save_answer, name="save_answer"),
    path("history/", views.interview_history, name="interview_history"),
    path(
        "history/<int:session_id>/",
        views.interview_history_detail,
        name="interview_history_detail",
    ),
]