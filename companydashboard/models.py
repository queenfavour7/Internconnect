from django.db import models
from django.conf import settings
from django.contrib.auth.models import User

# Create your models here.

class company(models.Model):
    # Identifies the specific company using the dashboard
    name = models.CharField(max_length=255, unique=True)
    registration_number = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class StudentActivityLog(models.Model):
    ACTIVITY_TYPES = (
        ('login', 'Login'),
        ('register', 'Registration'),
    )

    # Links the activity to the specific company being accessed
    company = models.ForeignKey(company, on_delete=models.CASCADE, related_name='activities')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    activity_type = models.CharField(max_length=10, choices=ACTIVITY_TYPES)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.company.name}) - {self.get_activity_type_display()}"


class UserCompanyMapping(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='company_profile')
    company = models.ForeignKey(company, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} belongs to {self.company.name}"


class InternshipProgram(models.Model):
    company = models.ForeignKey(company, on_delete=models.CASCADE, related_name="internship_programs")
    title = models.CharField(max_length=200)
    description = models.TextField()
    requirements = models.TextField(blank=True)
    state = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    available_slots = models.PositiveIntegerField(default=1)
    is_open = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.company.name}"
