from django.shortcuts import render, get_object_or_404
from .interview_ai import (generate_interview_question,review_interview_answer)
import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import InterviewSession, InterviewAnswer
from django.contrib.auth.decorators import login_required
@require_POST
def generate_question(request):

    try:
        data = json.loads(request.body)

        role = data.get("role")
        company = data.get("company")
        difficulty = data.get("difficulty")
        category = data.get("category")

        question = generate_interview_question(
            role,
            company,
            difficulty,
            category
        )

        return JsonResponse({
            "success": True,
            "question": question
        })

    except Exception as e:
        import traceback
        traceback.print_exc()

        return JsonResponse({
            "success": False,
            "error": "AI server is currently busy. Please try again in a few moments."
        })


# @require_POST
# def review_interview_answer(request):

#     try:
#         data = json.loads(request.body)

#         role = data.get("role")
#         difficulty = data.get("difficulty")
#         category = data.get("category")
#         question = data.get("question")
#         answer = data.get("answer")

#         review = review_answer(
#             role,
#             difficulty,
#             category,
#             question,
#             answer
#         )

#         return JsonResponse({
#             "success": True,
#             "review": review
#         })

#     except Exception as e:

#         return JsonResponse({
#             "success": False,
#             "error": str(e)
#         }, status=500)

@require_POST
def review_answer(request):

    try:

        data = json.loads(request.body)

        role = data.get("role")
        company = data.get("company")
        difficulty = data.get("difficulty")
        category = data.get("category")
        question = data.get("question")
        answer = data.get("answer")
        review = review_interview_answer(
            role,
            company,
            difficulty,
            category,
            question,
            answer
        )

        return JsonResponse({
            "success": True,
            "review": review
        })

    except Exception as e:

        import traceback
        traceback.print_exc()

        return JsonResponse({
            "success": False,
            "error": "AI review is currently unavailable."
        }, status=500)
def interview_practice(request):
    return render(request, "interview_practice/interview_practice.html")
@login_required
@require_POST
def start_interview(request):

    try:

        data = json.loads(request.body)

        role = data.get("role")
        company = data.get("company")

        difficulty = data.get("difficulty")

        session = InterviewSession.objects.create(

            user=request.user,

            role=role,

            company=company,

            difficulty=difficulty

        )

        return JsonResponse({

            "success": True,

            "session_id": session.id

        })

    except Exception as e:

        return JsonResponse({

            "success": False,

            "error": str(e)

        }, status=500)
    
@login_required
@require_POST
def save_answer(request):

    try:

        data = json.loads(request.body)

        session = InterviewSession.objects.get(
            id=data["session_id"],
            user=request.user
        )

        InterviewAnswer.objects.create(

            session=session,

            category=data["category"],

            question=data["question"],

            answer=data["answer"],

            feedback=data["review"],

            score=data["score"]

        )

        return JsonResponse({
            "success": True
        })

    except Exception as e:

        return JsonResponse({
            "success": False,
            "error": str(e)
        }, status=500)
    
def interview_history(request):

    sessions = InterviewSession.objects.filter(
        user=request.user
    ).order_by("-started_at")

    return render(
        request,
        "interview_practice/interview_history.html",
        {
            "sessions": sessions
        }
    )

def interview_history_detail(request, session_id):

    session = get_object_or_404(

        InterviewSession,

        id=session_id,

        user=request.user

    )

    answers = InterviewAnswer.objects.filter(

        session=session

    ).order_by("created_at")

    return render(

        request,

        "interview_practice/interview_history_detail.html",

        {

            "session": session,

            "answers": answers

        }

    )