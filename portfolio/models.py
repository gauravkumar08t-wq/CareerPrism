from django.db import models
from django.contrib.auth.models import User


class Portfolio(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    full_name = models.CharField(
        max_length=200
    )

    professional_title = models.CharField(
        max_length=200
    )

    professional_bio = models.TextField(
        blank=True
    )

    email = models.EmailField()

    github = models.URLField(
        blank=True
    )

    linkedin = models.URLField(
        blank=True
    )

    portfolio_url = models.URLField(
        blank=True
    )

    profile_image = models.ImageField(
        upload_to="profile_images/",
        blank=True,
        null=True
    )

    portfolio_score = models.IntegerField(
        default=0
    )

    ats_score = models.IntegerField(
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.full_name
    

class PortfolioProject(models.Model):

        portfolio = models.ForeignKey(
            Portfolio,
            on_delete=models.CASCADE,
            related_name="projects"
        )

        title = models.CharField(max_length=200)

        tech_stack = models.CharField(
            max_length=300
        )

        description = models.TextField()

        github = models.URLField(blank=True)

        live_demo = models.URLField(blank=True)

        order = models.IntegerField(default=1)

class PortfolioSkill(models.Model):

        portfolio = models.ForeignKey(
            Portfolio,
            on_delete=models.CASCADE,
            related_name="skills"   
        )

        skill = models.CharField(max_length=100)

class PortfolioEducation(models.Model):

    portfolio = models.ForeignKey(
        Portfolio,
        on_delete=models.CASCADE,
        related_name="educations"
    )

    college = models.CharField(max_length=200)

    degree = models.CharField(max_length=200)

    cgpa = models.CharField(
        max_length=20,
        blank=True
    )

    passing_year = models.CharField(
        max_length=20
    )

    order = models.IntegerField(default=1)

    def __str__(self):
        return self.college

class PortfolioExperience(models.Model):

    portfolio = models.ForeignKey(
        Portfolio,
        on_delete=models.CASCADE,
        related_name="experiences"
    )

    company = models.CharField(max_length=200)

    role = models.CharField(max_length=200)

    duration = models.CharField(max_length=100)

    description = models.TextField()

    order = models.IntegerField(default=1)

    def __str__(self):
        return self.company

class PortfolioCertification(models.Model):

    portfolio = models.ForeignKey(
        Portfolio,
        on_delete=models.CASCADE,
        related_name="certifications"
    )

    certificate_name = models.CharField(max_length=200)

    organization = models.CharField(max_length=200)

    year = models.CharField(max_length=20)

    order = models.IntegerField(default=1)

    def __str__(self):
        return self.certificate_name

class PortfolioAchievement(models.Model):

    portfolio = models.ForeignKey(
        Portfolio,
        on_delete=models.CASCADE,
        related_name="achievements"
    )

    achievement = models.TextField()

    order = models.IntegerField(default=1)

    def __str__(self):
        return self.achievement[:40]

        achievement = models.TextField()