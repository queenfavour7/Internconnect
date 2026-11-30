from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class user(AbstractUser):
    is_student = models.BooleanField(default=False)
    is_company = models.BooleanField(default=False)

class Studentprofile(models.Model):
    user = models.OneToOneField(user, on_delete=models.CASCADE, primary_key=True)
    major = models.CharField(max_length=100)
    end_date = models.IntegerField(null=True)

    def __str__(self):
        return f"self.user" -(self.end_date)

class companyprofile(models.Model):
    user = models.OneToOneField(user, on_delete=models.CASCADE, primary_key=True)
    company_name = models.CharField(max_length=200)
    website = models.URLField()

    def __str__(self):
        return self.company_name