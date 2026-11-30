from django.db import models
from django.conf import settings

# Create your models here.

class Student(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_profile')
    profile_picture = models.ImageField(upload_to='student_pictures/', blank=True, null=True)
    student_id = models.CharField(max_length=20, unique=True, blank=True, null=True)
    enrollment_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - Student Profile"
class InternshipApplication(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("accepted", "Accepted"),
        ("rejected", "Rejected"),
    ]

    student = models.ForeignKey(Student,on_delete=models.CASCADE, related_name="applications")
    program = models.ForeignKey("companydashboard.InternshipProgram", on_delete=models.CASCADE,related_name="applications")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "program"],
                name="unique_student_program_application"
            )
        ]

    def __str__(self):
        return f"{self.student.user.username} - {self.program.title}"


class SavedOpportunity(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE,related_name="saved_opportunities")
    program = models.ForeignKey("companydashboard.InternshipProgram",on_delete=models.CASCADE,related_name="saved_by_students")
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["student", "program"],name="unique_saved_opportunity")
        ]


class StudentNotification(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE,related_name="notifications")
    message = models.CharField(max_length=255)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.student.user.username}"
    