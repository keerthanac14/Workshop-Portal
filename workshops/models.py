from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.utils import timezone

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="profiles/", blank=True, null=True)
    def __str__(self): return f"{self.user.username}'s profile"

class Workshop(models.Model):
    title = models.CharField(max_length=200)
    speaker_name = models.CharField(max_length=120)
    session_date = models.DateTimeField()
    venue = models.CharField(max_length=200)
    seat_limit = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    description = models.TextField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name="workshops")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
    @property
    def is_upcoming(self): return self.session_date >= timezone.now()

class WorkshopProposal(models.Model):
    title = models.CharField(max_length=200)
    speaker_name = models.CharField(max_length=120)
    proposed_date = models.DateField()
    description = models.TextField()
    submitted_by = models.ForeignKey(User, on_delete=models.CASCADE)
    submitted_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
