from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .roadmap_ai import generate_roadmap
from .models import Roadmap, RoadmapProgress
from django.http import HttpResponse
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
)
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from reportlab.lib.units import inch
import os
from django.conf import settings
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import HexColor
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import landscape, A4
from reportlab.pdfgen import canvas
from datetime import date
def roadmap_generator(request):

    if request.method == "POST":

        data = {
            "target_role": request.POST.get("target_role"),
            "current_skills": request.POST.get("current_skills"),
            "current_level": request.POST.get("current_level"),
            "study_hours": request.POST.get("study_hours"),
            "learning_style": request.POST.get("learning_style"),
            "timeline": request.POST.get("months_timeline"),
        }

        result = generate_roadmap(data)
        roadmap = Roadmap.objects.create(
            user=request.user,
            career=data["target_role"],
            timeline=int(data["timeline"]),
            generated_json=result
            )
        for i, step in enumerate(result["steps"], start=1):
            status = "progress" if i == 1 else "upcoming"
            RoadmapProgress.objects.create(
                roadmap=roadmap,
                step_number=i,
                step_title=step["title"],
                week_number=i,
                status=status
                )

        return redirect("roadmap_generator")
    target_role = request.GET.get("target_role", "")
    show_form = request.GET.get("new") == "1"
    latest_roadmap = None

    if not show_form:
        latest_roadmap = (
            Roadmap.objects
            .filter(user=request.user)
            .order_by("-created_at")
            .first()
        )

    roadmap_steps = []
    completed = 0
    total = 0
    percentage = 0

    progress_list = []

    if latest_roadmap:

        progress_list = (
            RoadmapProgress.objects
            .filter(roadmap=latest_roadmap)
            .order_by("step_number")
        )

        total = progress_list.count()

        completed = progress_list.filter(status="done").count()

        if total > 0:
            percentage = int((completed / total) * 100)

        for step, progress in zip(
            latest_roadmap.generated_json["steps"],
            progress_list
        ):

            roadmap_steps.append({
                "title": step["title"],
                "duration": step["duration"],
                "description": step["description"],
                "goal": step.get("goal", ""),
                "weeks": step.get("weeks", []),
                "resources": step.get("resources", []),
                "practice": step.get("practice", []),
                "mini_project": step.get("mini_project", ""),
                "expected_outcome": step.get("expected_outcome", ""),
                "progress": progress,
            })


    return render(
    request,
    "roadmap_generator/roadmap_generator.html",
    {
        "roadmap": latest_roadmap.generated_json if latest_roadmap else None,
        "roadmap_steps": roadmap_steps,
        "completed": completed,
        "total": total,
        "percentage": percentage,
        "target_role": target_role,
        "show_form": show_form,
    }
)



def complete_step(request, progress_id):

    progress = get_object_or_404(
        RoadmapProgress,
        id=progress_id
    )

    progress.status = "done"
    progress.completed_on = timezone.now()
    progress.save()

    print("Current Step:", progress.step_number)

    next_step = RoadmapProgress.objects.filter(
        roadmap=progress.roadmap,
        step_number=progress.step_number + 1
    ).first()

    print("Next Step Object:", next_step)

    if next_step:
        print("Next Step Number:", next_step.step_number)
        print("Status Before:", next_step.status)

        if next_step.status == "upcoming":
            next_step.status = "progress"
            next_step.save()
            print("Updated to progress")

    if next_step and next_step.status == "upcoming":
        next_step.status = "progress"
        next_step.save()

    return redirect("roadmap_generator")

def export_roadmap_pdf(request):

    roadmap = (
        Roadmap.objects
        .filter(user=request.user)
        .order_by("-created_at")
        .first()
    )

    if not roadmap:
        return redirect("roadmap_generator")

    progress = RoadmapProgress.objects.filter(
        roadmap=roadmap
    ).order_by("step_number")

    completed = progress.filter(status="done").count()
    total = progress.count()
    remaining = total - completed
    percentage = int((completed/total)*100) if total else 0

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = (
        'attachment; filename="CareerPrism_Roadmap.pdf"'
    )

    doc = SimpleDocTemplate(response)

    styles = getSampleStyleSheet()

    title = styles["Heading1"]
    title.alignment = TA_CENTER
    title.textColor = HexColor("#6c5ce7")

    heading = styles["Heading2"]
    normal = styles["BodyText"]
    
    story = []

    logo_path = os.path.join(
    settings.BASE_DIR,
    "static",
    "image",
    "logo.png"
    )

    if os.path.exists(logo_path):
        logo = Image(logo_path, width=70, height=70)
        logo.hAlign = "CENTER"
        story.append(logo)

    story.append(Spacer(1, 12))

    story.append(Paragraph("CareerPrism", title))
    story.append(
        Paragraph("AI Career Roadmap", heading)
    )
    story.append(Spacer(1,20))

    story.append(
        Paragraph(f"<b>Career:</b> {roadmap.career}", normal)
    )

    story.append(
        Paragraph(f"<b>Timeline:</b> {roadmap.timeline} Months", normal)
    )

    story.append(
        Paragraph(f"<b>Progress:</b> {percentage}%", normal)
    )

    story.append(
        Paragraph(f"<b>Completed:</b> {completed}", normal)
    )

    story.append(
        Paragraph(f"<b>Remaining:</b> {remaining}", normal)
    )

    story.append(Spacer(1,25))

    story.append(
        Paragraph("Roadmap", heading)
    )

    story.append(Spacer(1,15))

    for step, prog in zip(
        roadmap.generated_json["steps"],
        progress
    ):

        story.append(
            Paragraph(
                f"<b>{step['title']}</b>",
                heading
            )
        )

        story.append(
            Paragraph(
                f"<b>Status:</b> {prog.status.title()}",
                normal
            )
        )

        story.append(
            Paragraph(
                f"<b>Duration:</b> {step['duration']}",
                normal
            )
        )

        story.append(
            Paragraph(
                f"<b>Goal:</b> {step['goal']}",
                normal
            )
        )

        story.append(
            Paragraph("<b>Weekly Plan</b>", normal)
        )

        for week in step["weeks"]:
            story.append(
                Paragraph("• " + week, normal)
            )

        story.append(
            Paragraph("<b>Resources</b>", normal)
        )

        for r in step["resources"]:
            story.append(
                Paragraph("• " + r, normal)
            )
            story.append(
            Paragraph("<b>Practice</b>", normal)
        )

        for p in step["practice"]:
            story.append(
                Paragraph("• " + p, normal)
            )

            story.append(
            Paragraph(
                "<b>Mini Project</b>",
                normal
            )
        )

        story.append(
            Paragraph(
                step["mini_project"],
                normal
            )
        )


        story.append(
            Paragraph(
                "<b>Expected Outcome</b>",
                normal
            )
        )

        story.append(
            Paragraph(
                step["expected_outcome"],
                normal
            )
        )

        story.append(
            Spacer(1,20)
        )


    story.append(
        Paragraph("Achievements", heading)
    )

    for step, prog in zip(
        roadmap.generated_json["steps"],
        progress
    ):

        if prog.status == "done":

            story.append(
                Paragraph(
                    "✓ " + step["title"],
                    normal
                )
            )

        story.append(Spacer(1,30))

    story.append(
        Paragraph(
            "Generated by CareerPrism",
            heading
        )
    )

    story.append(
        Paragraph(
            "AI Powered Career Guidance",
            normal
        )
    )

    doc.build(story)

    return response

def download_certificate(request):

    roadmap = (
        Roadmap.objects
        .filter(user=request.user)
        .order_by("-created_at")
        .first()
    )

    if not roadmap:
        return redirect("roadmap_generator")

    progress = RoadmapProgress.objects.filter(
        roadmap=roadmap
    )

    completed = progress.filter(status="done").count()
    total = progress.count()

    percentage = int((completed / total) * 100) if total else 0

    # Don't allow download until roadmap is complete
    if percentage < 100:
        return HttpResponse(
            "Complete your roadmap first.",
            status=403
        )

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = (
        'attachment; filename="CareerPrism_Certificate.pdf"'
    )

    c = canvas.Canvas(
        response,
        pagesize=landscape(A4)
    )

    width, height = landscape(A4)

    # Border
    c.setStrokeColor(HexColor("#6c5ce7"))
    c.setLineWidth(6)
    c.rect(30, 30, width-60, height-60)

    # Logo (optional)
    logo_path = os.path.join(
        settings.BASE_DIR,
        "static",
        "image",
        "logo.png"
    )

    if os.path.exists(logo_path):
        c.drawImage(
            logo_path,
            width/2-35,
            height-130,
            width=70,
            height=70,
            preserveAspectRatio=True
        )

    # Title
    c.setFont("Helvetica-Bold", 30)
    c.drawCentredString(
        width/2,
        height-170,
        "CERTIFICATE OF COMPLETION"
    )

    # Text
    c.setFont("Helvetica", 18)
    c.drawCentredString(
        width/2,
        height-220,
        "This certificate is proudly presented to"
    )

    # User Name
    c.setFont("Helvetica-Bold", 28)
    c.drawCentredString(
        width/2,
        height-270,
        request.user.get_full_name() or request.user.username
    )

    # Completion Text
    c.setFont("Helvetica", 18)
    c.drawCentredString(
        width/2,
        height-320,
        f"For successfully completing the {roadmap.career} Roadmap"
    )

    # Date
    c.drawCentredString(
        width/2,
        height-360,
        f"Date : {date.today().strftime('%d %B %Y')}"
    )

    # Footer
    c.setFont("Helvetica-Bold", 16)
    c.drawString(90, 90, "Career Mentor")

    c.drawRightString(
        width-90,
        90,
        "CareerPrism AI"
    )

    c.save()

    return response