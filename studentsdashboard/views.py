from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.views.decorators.http import require_POST

from companydashboard.models import InternshipProgram
from .models import Student, InternshipApplication, SavedOpportunity

# Create your views here.

@login_required
def student_dashboard(request):
    # This fetches or creates the Student instance for the logged-in user
    student, _ = Student.objects.get_or_create(user=request.user)
    
    programs = InternshipProgram.objects.filter(
        is_open=True,
        available_slots__gt=0,
    ).select_related("company").order_by("-created_at")

    states = sorted({
        (getattr(p, "state", "") or getattr(p.company, "state", "")).strip()
        for p in programs
        if (getattr(p, "state", "") or getattr(p.company, "state", "")).strip()
    })
    
    cities = sorted({
        (getattr(p, "city", "") or getattr(p.company, "city", "")).strip()
        for p in programs
        if (getattr(p, "city", "") or getattr(p.company, "city", "")).strip()
    })
    
    # Pass student=student instead of request.user
    applications = InternshipApplication.objects.filter(student=student).select_related("program", "program__company")
    saved_opportunities = SavedOpportunity.objects.filter(student=student).select_related("program", "program__company")
    
    applied_ids = set(applications.values_list("program_id", flat=True))
    saved_ids = set(saved_opportunities.values_list("program_id", flat=True))
    context = {

        "student": student,
        "student_name": (request.user.get_full_name().strip() or request.user.username),
        "programs": programs,
        "applications": applications,
        "saved_opportunities": saved_opportunities,
        "applied_ids": applied_ids,
        "saved_ids": saved_ids,
        "application_count": applications.count(),
        "saved_count": saved_opportunities.count(),
        "pending_count": applications.filter(status="pending").count(),
        "accepted_count": applications.filter(status="accepted").count(),
    }

    return render(request, "students.html", context)

@login_required
def apply_for_internship(request, program_id):
    student, _ = Student.objects.get_or_create(user=request.user)
    program = InternshipProgram.objects.filter(pk=program_id, is_open=True, available_slots__gt=0).first()

    if program is None:
        messages.error(request, "This internship is no longer available.")
        return redirect("studentsdashboard:student_dashboard")
        
    try:
        with transaction.atomic():
            # Pass student=student instead of request.user
            InternshipApplication.objects.get_or_create(
                student=student,
                program=program,
            )
        messages.success(request, "Your application has been submitted.")
    except IntegrityError:
        messages.error(request, "Unable to submit your application.")

    return redirect("studentsdashboard:student_dashboard")

@login_required
def toggle_saved_opportunity(request, program_id):
    student, _ = Student.objects.get_or_create(user=request.user)
    program = InternshipProgram.objects.filter(pk=program_id).first()

    if program is None:
        messages.error(request, "Internship opportunity not found.")
        return redirect("studentsdashboard:student_dashboard")

    # Pass student=student instead of request.user
    saved, created = SavedOpportunity.objects.get_or_create(student=student, program=program)
    if created:
        messages.success(request, "Internship saved.")
    else:
        saved.delete()
        messages.success(request, "Internship removed from saved opportunities.")

    return redirect("studentsdashboard:student_dashboard")

@login_required
def auth_callback_redirect(request):
    account_type = request.POST.get('account_type') or request.GET.get('account_type')
    
    if account_type == 'company':
        return redirect('companydashboard:company_dashboard')
    if Student.objects.filter(user=request.user).exists() or account_type == 'student':
        return redirect('studentsdashboard:student_dashboard')
        
    return redirect('login:login')
