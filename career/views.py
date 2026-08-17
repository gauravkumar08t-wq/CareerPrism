from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .ai_service import analyze_career
from .models import CareerAnalysis


@login_required
def career_analysis(request):

    if request.method == "POST":

        education = request.POST.get("education_level")
        experience = request.POST.get("experience_level")
        skills = request.POST.get("skills")
        career_priority = request.POST.getlist("career_priority")
        interests = request.POST.getlist("interests")
        personality = request.POST.getlist("personality_traits")
        work_mode = request.POST.get("work_mode")
        company = request.POST.get("company")
        studies = request.POST.get("studies")
        location = request.POST.get("location")
        subjects = request.POST.get("subjects")
        certificates = request.POST.get("certificates")
        projects = request.POST.get("projects")
        about = request.POST.get("about_yourself")

        user_data = {
            "education": education,
            "experience": experience,
            "skills": skills,
            "career_priority": career_priority,
            "interests": interests,
            "personality": personality,
            "work_mode": work_mode,
            "company": company,
            "higher_studies": studies,
            "location": location,
            "subjects": subjects,
            "certificates": certificates,
            "projects": projects,
            "about": about,
        }

        # ---------------------------------------
        # Call Gemini AI
        # ---------------------------------------

        try:
            result = analyze_career(user_data)

        except Exception as e:

            print("Gemini AI Error:", e)

            return render(
                request,
                "career_analysis/career_analysis.html",
                {
                    "recommendations": None,
                    "ai_error": True,
                    "error_message": (
                        "Our AI service is temporarily busy. "
                        "Please wait a few seconds and try again."
                    ),
                }
            )

        # ---------------------------------------
        # Validate AI response
        # ---------------------------------------

        if not result or not result.get("recommendations"):

            return render(
                request,
                "career_analysis/career_analysis.html",
                {
                    "recommendations": None,
                    "ai_error": True,
                    "error_message": (
                        "We couldn't generate your career recommendations "
                        "right now. Please try again."
                    ),
                }
            )

        # ---------------------------------------
        # Save Career Analysis
        # ---------------------------------------

        CareerAnalysis.objects.update_or_create(
            user=request.user,
            defaults={
                "education": education,
                "experience": experience,
                "skills": skills,

                "target_role": (
                    result["recommendations"][0].get("title", "")
                ),

                "interests": interests,
                "personality": personality,
                "work_mode": work_mode,
                "company": company,
                "higher_studies": studies,
                "location": location,
                "subjects": subjects,
                "certificates": certificates,
                "projects": projects,
                "about": about,

                "ai_result": result,
            }
        )

        # ---------------------------------------
        # Show recommendations
        # ---------------------------------------

        return render(
            request,
            "career_analysis/career_analysis.html",
            {
                "recommendations": result["recommendations"],
                "ai_error": False,
            }
        )

    # ---------------------------------------
    # GET request
    # ---------------------------------------

    return render(
        request,
        "career_analysis/career_analysis.html",
        {
            "recommendations": None,
            "ai_error": False,
        }
    )