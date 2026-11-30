from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import ActivityLog
from studentsdashboard.models import Student, InternshipApplication, SavedOpportunity
from companydashboard.models import company, UserCompanyMapping, InternshipProgram


def get_user_role(user):
    if hasattr(user, 'student_profile'):
        return 'Student'
    elif hasattr(user, 'company_profile'):
        return 'Company'
    elif user.is_superuser or user.is_staff:
        return 'Admin'
    return 'User'


def get_client_ip(request):
    if not request:
        return None
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')


# --- AUTHENTICATION SIGNALS (STUDENTS, COMPANIES & ADMINS) ---

@receiver(user_logged_in)
def log_user_login(sender, request, user, **kwargs):
    role = get_user_role(user)
    extra_info = f" ({user.company_profile.company.name})" if role == 'Company' else ""
    
    ActivityLog.objects.create(
        user=user,
        role=role,
        action=f"Logged into the platform{extra_info}",
        ip_address=get_client_ip(request)
    )


@receiver(user_logged_out)
def log_user_logout(sender, request, user, **kwargs):
    if user:
        ActivityLog.objects.create(
            user=user,
            role=get_user_role(user),
            action="Logged out",
            ip_address=get_client_ip(request)
        )


# --- STUDENT SIGNALS ---

@receiver(post_save, sender=Student)
def log_student_registration(sender, instance, created, **kwargs):
    if created:
        ActivityLog.objects.create(
            user=instance.user,
            role="Student",
            action=f"Registered a new student profile (ID: {instance.student_id or 'N/A'})"
        )


@receiver(post_save, sender=InternshipApplication)
def log_student_application(sender, instance, created, **kwargs):
    if created:
        ActivityLog.objects.create(
            user=instance.student.user,
            role="Student",
            action=f"Applied for '{instance.program.title}' at {instance.program.company.name}"
        )
    else:
        ActivityLog.objects.create(
            user=instance.student.user,
            role="Company/System",
            action=f"Application for '{instance.program.title}' updated to {instance.get_status_display()}"
        )


@receiver(post_save, sender=SavedOpportunity)
def log_saved_opportunity(sender, instance, created, **kwargs):
    if created:
        ActivityLog.objects.create(
            user=instance.student.user,
            role="Student",
            action=f"Saved internship: '{instance.program.title}'"
        )


# --- COMPANY SIGNALS ---

@receiver(post_save, sender=UserCompanyMapping)
def log_company_registration(sender, instance, created, **kwargs):
    if created:
        ActivityLog.objects.create(
            user=instance.user,
            role="Company",
            action=f"Registered company account for '{instance.company.name}'"
        )


@receiver(post_save, sender=InternshipProgram)
def log_internship_program(sender, instance, created, **kwargs):
    # Find the user linked to this company via UserCompanyMapping
    mapping = UserCompanyMapping.objects.filter(company=instance.company).first()
    if mapping:
        status_text = "Open" if instance.is_open else "Closed"
        action_text = (
            f"Posted new internship: '{instance.title}' ({instance.available_slots} slots in {instance.city}, {instance.state})"
            if created else
            f"Updated internship '{instance.title}' (Status: {status_text}, Slots: {instance.available_slots})"
        )
        ActivityLog.objects.create(
            user=mapping.user,
            role="Company",
            action=action_text
        )
