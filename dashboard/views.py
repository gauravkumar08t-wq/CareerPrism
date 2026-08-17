from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from career.models import CareerAnalysis
from roadmap.models import Roadmap, RoadmapProgress
from portfolio.models import Portfolio
from interview.models import InterviewSession


@login_required
def dashboard(request):

    # Get the full name from the logged-in user
    full_name = request.user.first_name.strip()

    # If no name exists, use username
    if not full_name:
        full_name = request.user.username

    # First name only
    first_name = full_name.split()[0]

    # Initials
    initials = "".join(
        word[0].upper()
        for word in full_name.split()
    )

    # --------------------------------
    # Get latest user data
    # --------------------------------

    career = CareerAnalysis.objects.filter(
        user=request.user
    ).order_by("-created_at").first()

    roadmap = Roadmap.objects.filter(
        user=request.user
    ).order_by("-created_at").first()

    portfolio = Portfolio.objects.filter(
        user=request.user
    ).order_by("-created_at").first()

    interview = InterviewSession.objects.filter(
        user=request.user
    ).order_by("-started_at").first()

    # --------------------------------
    # Career Analysis
    # --------------------------------

    recommendations = []
    top_career = None

    if career and career.ai_result:
        recommendations = career.ai_result.get(
            "recommendations",
            []
        )

        if recommendations:
            top_career = recommendations[0]

    # Number of career recommendations
    career_matches = len(recommendations)

    # --------------------------------
    # Roadmap Progress
    # --------------------------------

    roadmap_progress = 0
    completed_steps = 0
    total_steps = 0
    milestones = []

    if roadmap:

        progress = RoadmapProgress.objects.filter(
            roadmap=roadmap
        ).order_by("step_number")

        total_steps = progress.count()

        completed_steps = progress.filter(
            status="done"
        ).count()

        if total_steps > 0:
            roadmap_progress = int(
                (completed_steps / total_steps) * 100
            )

            # First 4 roadmap milestones
            milestones = progress[:4]

    # --------------------------------
    # Interview Count
    # --------------------------------

    interview_count = InterviewSession.objects.filter(
        user=request.user
    ).count()

    # --------------------------------
    # Dashboard Context
    # --------------------------------

    context = {
        "first_name": first_name,
        "full_name": full_name,
        "initials": initials,

        "career": career,
        "roadmap": roadmap,
        "portfolio": portfolio,
        "interview": interview,

        "top_career": top_career,
        "career_matches": career_matches,

        "roadmap_progress": roadmap_progress,
        "completed_steps": completed_steps,
        "total_steps": total_steps,

        "interview_count": interview_count,

        "milestones": milestones,
    }

    return render(
        request,
        "dashboard/dashboard.html",
        context
    )