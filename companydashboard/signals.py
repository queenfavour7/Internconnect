# companydashboard/signals.py
from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver
from .models import StudentActivityLog

@receiver(user_logged_in)
def log_student_login(sender, request, user, **kwargs):
    # Check if the user belongs to a specific company profile
    if hasattr(user, 'company_profile') and not user.is_staff:
        user_company = user.company_profile.company
        StudentActivityLog.objects.create(
            user=user, 
            company=user_company, 
            activity_type='login'
        )
