from django.db import models
from django.contrib.auth.models import User


class CareerAnalysis(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    education = models.CharField(max_length=200)

    experience = models.CharField(max_length=100)

    skills = models.TextField()

    target_role = models.CharField(max_length=200)

    interests = models.JSONField(default=list)

    personality = models.JSONField(default=list)

    work_mode = models.CharField(max_length=100)

    company = models.CharField(max_length=200)

    higher_studies = models.CharField(
        max_length=200,
        blank=True
    )

    location = models.CharField(
        max_length=200,
        blank=True
    )

    subjects = models.TextField(blank=True)

    certificates = models.TextField(blank=True)

    projects = models.TextField(blank=True)

    about = models.TextField(blank=True)

    ai_result = models.JSONField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.target_role