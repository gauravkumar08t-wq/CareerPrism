from django.db import models
from django.contrib.auth.models import User

class Feedback(models.Model):

    user=models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    name=models.CharField(max_length=100)

    email=models.EmailField(blank=True)

    rating_career=models.CharField(max_length=20)

    rating_roadmap=models.CharField(max_length=20)

    rating_portfolio=models.CharField(max_length=20)

    rating_interview=models.CharField(max_length=20)

    rating_progress=models.CharField(max_length=20)

    overall_rating=models.IntegerField()

    category=models.CharField(max_length=100,blank=True)

    message=models.TextField(blank=True)

    created_at=models.DateTimeField(auto_now_add=True)
# Create your models here.
