from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import (
    Portfolio,
    PortfolioSkill,
    PortfolioProject,
    PortfolioEducation,
    PortfolioExperience,
    PortfolioCertification,
    PortfolioAchievement,
)
from django.http import JsonResponse
from google import genai
from dotenv import load_dotenv
import os
from django.contrib import messages
from .portfolio_ai import generate_portfolio
from io import BytesIO

from django.http import FileResponse

from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from reportlab.lib.units import inch

from reportlab.lib.units import inch
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

from django.views.decorators.http import require_POST

@require_POST
@login_required
def generate_bio(request):

    title = request.POST.get("title")
    skills = request.POST.get("skills")

    prompt = f"""
    Write a professional portfolio bio.

    Professional Title:
    {title}

    Skills:
    {skills}

    Keep it around 120 words.
    Make it recruiter friendly.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return JsonResponse({
        "bio": response.text
    })
@login_required
def generate_ai_portfolio(request):

    if request.method == "POST":

        data = generate_portfolio(request.POST)

        return JsonResponse(data)
@login_required
def new_portfolio(request):

    portfolio = Portfolio.objects.get(user=request.user)

    PortfolioSkill.objects.filter(portfolio=portfolio).delete()

    PortfolioProject.objects.filter(portfolio=portfolio).delete()

    PortfolioEducation.objects.filter(portfolio=portfolio).delete()

    PortfolioExperience.objects.filter(portfolio=portfolio).delete()

    PortfolioCertification.objects.filter(portfolio=portfolio).delete()

    PortfolioAchievement.objects.filter(portfolio=portfolio).delete()

    portfolio.full_name = request.user.get_full_name()

    portfolio.professional_title = ""

    portfolio.professional_bio = ""

    portfolio.email = request.user.email

    portfolio.github = ""

    portfolio.linkedin = ""

    portfolio.portfolio_url = ""

    if portfolio.profile_image:
        portfolio.profile_image.delete(save=False)

    portfolio.profile_image = None

    portfolio.portfolio_score = 0

    portfolio.ats_score = 0

    portfolio.save()

    messages.success(
        request,
        "New portfolio form is ready."
    )

    return redirect("portfolio_builder")
@login_required
def generate_project_description(request):

    if request.method == "POST":

        title = request.POST.get("title")

        tech = request.POST.get("tech")

        prompt = f"""
Write a professional portfolio project description.

Project:
{title}

Technologies:
{tech}

Mention features, scalability,
user experience.

Keep it under 120 words.
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        return JsonResponse({
            "description": response.text
        })
@login_required
def generate_achievement(request):

    if request.method == "POST":

        skills = request.POST.get("skills")

        prompt = f"""
Generate one impressive resume achievement.

Skills:
{skills}

Keep it under 25 words.
Use action verbs.
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        return JsonResponse({
            "achievement": response.text
        })
    
@login_required
def generate_experience(request):

    if request.method == "POST":

        role = request.POST.get("role")
        company = request.POST.get("company")

        prompt = f"""
Write a professional work experience description.

Role:
{role}

Company:
{company}

Keep it under 100 words.
Mention responsibilities, impact, teamwork and achievements.
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        return JsonResponse({
            "description": response.text
        })

@login_required
def portfolio_builder(request):

    portfolio, created = Portfolio.objects.get_or_create(
        user=request.user,
        defaults={
            "full_name": request.user.get_full_name(),
            "email": request.user.email,
            "professional_title": "",
        }
    )

    if request.method == "POST":

        portfolio.full_name = request.POST.get("full_name")

        portfolio.professional_title = request.POST.get("title")

        portfolio.professional_bio = request.POST.get("bio")

        portfolio.email = request.POST.get("email")

        portfolio.github = request.POST.get("github")

        portfolio.linkedin = request.POST.get("linkedin")

        portfolio.portfolio_url = request.POST.get("portfolio_url")
        
        if request.FILES.get("profile_image"):
             portfolio.profile_image = request.FILES["profile_image"]

        portfolio.save()
        
    # Save Skills
        PortfolioSkill.objects.filter(
            portfolio=portfolio
        ).delete()

        skills = request.POST.getlist("skills[]")

        for skill in skills:

            if skill.strip():

                PortfolioSkill.objects.create(
                    portfolio=portfolio,
                    skill=skill.strip()
                )


                # Save Projects
        PortfolioProject.objects.filter(
            portfolio=portfolio
        ).delete()

        titles = request.POST.getlist("project_title[]")
        techs = request.POST.getlist("project_tech[]")
        githubs = request.POST.getlist("project_github[]")  
        demos = request.POST.getlist("project_demo[]")
        descriptions = request.POST.getlist("project_desc[]")

        print("Titles:", titles)
        print("Techs:", techs)
        print("Githubs:", githubs)
        print("Demos:", demos)
        print("Descriptions:", descriptions)

        for i in range(len(titles)):

            if titles[i].strip():
                PortfolioProject.objects.create(
                    portfolio=portfolio,
                    title=titles[i],
                    tech_stack=techs[i],
                    description=descriptions[i],
                    github=githubs[i],
                    live_demo=demos[i],
                    order=i + 1
                )

        # Save Education

        PortfolioEducation.objects.filter(
            portfolio=portfolio
        ).delete()

        colleges = request.POST.getlist("college[]")
        degrees = request.POST.getlist("degree[]")
        cgpas = request.POST.getlist("cgpa[]")
        years = request.POST.getlist("passing_year[]")

        for i in range(len(colleges)):

            if colleges[i].strip():

                PortfolioEducation.objects.create(
                    portfolio=portfolio,
                    college=colleges[i],
                    degree=degrees[i],
                    cgpa=cgpas[i],
                    passing_year=years[i],
                    order=i + 1
                )


        # Save Experience

        PortfolioExperience.objects.filter(
            portfolio=portfolio
        ).delete()

        companies = request.POST.getlist("company[]")
        roles = request.POST.getlist("role[]")
        durations = request.POST.getlist("duration[]")
        descriptions = request.POST.getlist("description[]")

        for i in range(len(companies)):

            if companies[i].strip():

                PortfolioExperience.objects.create(
                    portfolio=portfolio,
                    company=companies[i],
                    role=roles[i],
                    duration=durations[i],
                    description=descriptions[i],
                    order=i + 1
                )

    # Save Certifications

        PortfolioCertification.objects.filter(
            portfolio=portfolio
        ).delete()

        names = request.POST.getlist("certificate_name[]")
        orgs = request.POST.getlist("organization[]")
        years = request.POST.getlist("certificate_year[]")

        for i in range(len(names)):

            if names[i].strip():

                PortfolioCertification.objects.create(
                    portfolio=portfolio,
                    certificate_name=names[i],
                    organization=orgs[i],
                    year=years[i],
                    order=i + 1
                )
    # Save Achievements

        PortfolioAchievement.objects.filter(
            portfolio=portfolio
        ).delete()

        achievements = request.POST.getlist("achievement[]")

        for i in range(len(achievements)):

            if achievements[i].strip():

                PortfolioAchievement.objects.create(
                    portfolio=portfolio,
                    achievement=achievements[i],
                    order=i + 1
                )


        return redirect("portfolio_builder")
    skills = PortfolioSkill.objects.filter(
    portfolio=portfolio
    )
    projects = PortfolioProject.objects.filter(
    portfolio=portfolio
    ).order_by("order")
        
    educations = PortfolioEducation.objects.filter(
    portfolio=portfolio
    ).order_by("order")

    experiences = PortfolioExperience.objects.filter(
    portfolio=portfolio
    ).order_by("order")

    certifications = PortfolioCertification.objects.filter(
    portfolio=portfolio
    ).order_by("order")

    achievements = PortfolioAchievement.objects.filter(
    portfolio=portfolio
    ).order_by("order")


    

    return render(
            request,
            "portfolio_builder/portfolio_builder.html",
            {
                "portfolio": portfolio,
                "skills": skills,
                "projects": projects,
                "educations": educations,
                "experiences": experiences,
                "certifications": certifications,
                "achievements": achievements,
            }
        )

from io import BytesIO
from django.http import FileResponse
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


@login_required
def download_portfolio_pdf(request):
    portfolio = Portfolio.objects.get(user=request.user)

    skills = PortfolioSkill.objects.filter(portfolio=portfolio)

    projects = PortfolioProject.objects.filter(
        portfolio=portfolio
    ).order_by("order")

    educations = PortfolioEducation.objects.filter(
        portfolio=portfolio
    ).order_by("order")

    experiences = PortfolioExperience.objects.filter(
        portfolio=portfolio
    ).order_by("order")

    certifications = PortfolioCertification.objects.filter(
        portfolio=portfolio
    ).order_by("order")

    achievements = PortfolioAchievement.objects.filter(
        portfolio=portfolio
    ).order_by("order")
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer)
    width = 595
    height = 842
    pdf.setFillColor(HexColor("#4F46E5"))
    pdf.rect(0, height-130, width, 130, fill=1)
    
    if portfolio.profile_image:
        try:

            img = ImageReader(portfolio.profile_image.path)

            pdf.drawImage(
                img,
                40,
                height-110,
                width=70,
                height=70,
                preserveAspectRatio=True,
                mask='auto'
            )

        except:
            pass
    pdf.setFillColor(white)

    pdf.setFont("Helvetica-Bold",22)

    pdf.drawString(
        130,
        height-55,
        portfolio.full_name
        )

    pdf.setFont(
        "Helvetica",
        13
        )

    pdf.drawString(
        130,
        height-80,
        portfolio.professional_title
        )
    pdf.setFont(
        "Helvetica",
        10
        )

    pdf.drawString(
        130,
        height-100,
        portfolio.email
        )
    pdf.drawString(
        320,
        height-80,
        portfolio.github
        )
    pdf.drawString(
        320,
        height-100,
        portfolio.linkedin
        )

    y = height-160

    def heading(text):
        nonlocal y
        pdf.setFillColor( HexColor("#4F46E5"))
        pdf.setFont("Helvetica-Bold",14)
        pdf.drawString(40,y,text)
        y -= 18
        
        pdf.setStrokeColor(HexColor("#4F46E5"))
        pdf.line( 40, y, 555, y)
        y -= 20
    heading("Professional Summary")
    pdf.setFillColor(HexColor("#333333"))
    pdf.setFont("Helvetica", 10)
    text = pdf.beginText(40, y)
    for line in portfolio.professional_bio.split(". "):
        if line.strip():text.textLine(line.strip())
    pdf.drawText(text)
    y = text.getY() - 25
    
    heading("Technical Skills")
    x = 40
    for skill in skills:
        pdf.setFillColor(HexColor("#EEF2FF"))
        pdf.roundRect(x, y-12, 85, 22, 8, fill=1, stroke=0)
        pdf.setFillColor(HexColor("#4F46E5"))
        pdf.setFont("Helvetica-Bold",9)
        pdf.drawCentredString(x+42, y-4, skill.skill)
        x += 95
        if x > 470: 
            x = 40 
            y -= 28 
            y -= 35 
        
    heading("Education")
    pdf.setFont("Helvetica",10)
    for edu in educations:
        pdf.setFillColor(HexColor("#111827"))
        pdf.setFont("Helvetica-Bold",11)
        pdf.drawString(40,y,edu.degree)
        y -= 15
        pdf.setFont("Helvetica",10)
        pdf.drawString(40,y,edu.college)
        pdf.drawRightString(555,y,f"CGPA: {edu.cgpa} | {edu.passing_year}")
        y -= 30
    heading("Projects")
    for project in projects:
        pdf.setFillColor(HexColor("#F8FAFC"))
        pdf.roundRect(35, y-65, 520, 70, 8, fill=1, stroke=0 )
        pdf.setFillColor(HexColor("#111827"))
        pdf.setFont( "Helvetica-Bold", 11 )
        pdf.drawString( 45, y-10, project.title )
        pdf.setFont( "Helvetica", 9 )
        pdf.drawString( 45, y-25, "Tech: " + project.tech_stack )
        pdf.drawString( 45, y-40, project.github )
        pdf.drawRightString( 545, y-40, project.live_demo )
        y -= 85
            
    heading("Experience")
    for exp in experiences:
        pdf.setFont("Helvetica-Bold",11)
        pdf.setFillColor(HexColor("#111827"))
        pdf.drawString( 40, y, exp.role )
        pdf.drawRightString( 555, y, exp.duration)
        y -= 15
        pdf.setFont("Helvetica",10)
        pdf.drawString( 40, y, exp.company)
        y -= 15
        text = pdf.beginText(40, y)
        for line in exp.description.split(". "):
            if line.strip():
                text.textLine(line.strip())
        pdf.drawText(text)
        y = text.getY()-20
            
    heading("Certifications")
    pdf.setFont("Helvetica",10)
    for cert in certifications:
        pdf.drawString( 40, y, f"• {cert.certificate_name} - {cert.organization} ({cert.year})")
        y -= 18
        y -= 10

    heading("Achievements")
    pdf.setFont("Helvetica",10)
    for ach in achievements:
        pdf.drawString(40,y,"• " + ach.achievement)
        y -= 18
    pdf.setStrokeColor(HexColor("#4F46E5"))
    pdf.line(40,40,555,40)
    pdf.setFillColor(HexColor("#6B7280"))
    pdf.setFont("Helvetica",9)
    pdf.drawString( 40, 25, "Generated by CareerPrism AI" )
    pdf.drawRightString( 555, 25, "www.careerprism.ai" )

    pdf.save()

    buffer.seek(0)

    return FileResponse( buffer, as_attachment=True, filename="CareerPrism_Portfolio.pdf" )