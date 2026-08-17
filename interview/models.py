from django.db import models
from django.contrib.auth.models import User


class InterviewSession(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    role = models.CharField(max_length=100)

    company = models.CharField(max_length=100)

    difficulty = models.CharField(max_length=30)

    started_at = models.DateTimeField(auto_now_add=True)

    completed = models.BooleanField(default=False)

    final_score = models.FloatField(default=0)

    def __str__(self):
        return f"{self.user.username} - {self.role}"

class InterviewAnswer(models.Model):

    session = models.ForeignKey(
        InterviewSession,
        on_delete=models.CASCADE,
        related_name="answers"
    )

    category = models.CharField(max_length=30)

    question = models.TextField()

    answer = models.TextField()

    score = models.FloatField(default=0)

    feedback = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question[:40]