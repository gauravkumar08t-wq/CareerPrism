from django.db import models
from django.contrib.auth.models import User


class Roadmap(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    career = models.CharField(max_length=200)

    timeline = models.IntegerField()

    generated_json = models.JSONField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.career


class RoadmapProgress(models.Model):

    STATUS_CHOICES = [
        ("upcoming", "Upcoming"),
        ("progress", "Progress"),
        ("done", "Done"),
    ]

    roadmap = models.ForeignKey(
        Roadmap,
        on_delete=models.CASCADE
    )

    step_number = models.IntegerField()

    step_title = models.CharField(max_length=255)

    week_number = models.IntegerField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="upcoming"
    )

    completed_on = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.step_title
    
class Certificate(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    roadmap = models.OneToOneField(Roadmap, on_delete=models.CASCADE)

    certificate_id = models.CharField(max_length=20, unique=True)

    issued_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.certificate_id