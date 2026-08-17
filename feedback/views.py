from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Feedback


@login_required
def feedback(request):

    if request.method == "POST":

        Feedback.objects.create(
            user=request.user,
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            rating_career=request.POST.get("rating_career"),
            rating_roadmap=request.POST.get("rating_roadmap"),
            rating_portfolio=request.POST.get("rating_portfolio"),
            rating_interview=request.POST.get("rating_interview"),
            rating_progress=request.POST.get("rating_progress"),
            overall_rating=int(request.POST.get("overall_rating") or 0),
            category=request.POST.get("category"),
            message=request.POST.get("feedback_text"),
        )

        return render(request, "feedback/feedback.html", {
            "success": True
        })
        return redirect("dashboard")

    return render(request, "feedback/feedback.html")