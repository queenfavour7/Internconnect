from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import UserCompanyMapping, company, StudentActivityLog, InternshipProgram
from studentsdashboard.models import InternshipApplication


def company_view(request):
    """
    Renders the company workspace dashboard layout cleanly and handles publishing programs.
    """
    if request.user.is_authenticated:
        mapping = UserCompanyMapping.objects.select_related("company").filter(user=request.user).first()

        if mapping:
            company_name = mapping.company.name
            company_profile = mapping.company
        else:
            company_name = request.user.get_full_name().strip() or request.user.username
            company_profile = None
    else:
        company_name = ""
        company_profile = None

    # --- HANDLE PUBLISHING A NEW INTERNSHIP PROGRAM ---
    if request.method == "POST":
        if not company_profile:
            messages.error(request, "You must be logged in with a company account to publish programs.")
            return redirect("companydashboard:index")

        title = request.POST.get("title")
        state = request.POST.get("state")
        city = request.POST.get("city")
        available_slots = int(request.POST.get("available_slots") or 1)
        is_open = request.POST.get("is_open") == "true"
        description = request.POST.get("description")
        requirements = request.POST.get("requirements", "")

        InternshipProgram.objects.create(
            company=company_profile,
            title=title,
            state=state,
            city=city,
            available_slots=available_slots,
            is_open=is_open,
            description=description,
            requirements=requirements,
        )
        messages.success(request, "Internship program published permanently!")
        return redirect("companydashboard:index")

    # --- LOAD EXISTING PROGRAMS & APPLICANTS ---
    if company_profile:
        programs = InternshipProgram.objects.filter(company=company_profile).order_by("-created_at")
        applications = InternshipApplication.objects.filter(program__company=company_profile).select_related("student__user", "program")
    else:
        programs = []
        applications = []

    context = {
        "company_name": company_name,
        "company_profile": company_profile,
        "programs": programs,
        "applications": applications,
    }

    # This return belongs to company_view
    return render(request, "company.html", context)


def update_application_status(request, application_id):
    """
    Handles Accept and Reject decisions for student applications.
    """
    if request.method == "POST" and request.user.is_authenticated:
        mapping = UserCompanyMapping.objects.select_related("company").filter(user=request.user).first()
        if not mapping:
            messages.error(request, "Company account not found.")
            return redirect("companydashboard:index")

        application = get_object_or_404(
            InternshipApplication,
            id=application_id,
            program__company=mapping.company
        )

        decision = request.POST.get("decision")
        if decision in ["accepted", "rejected"]:
            application.status = decision
            application.save()
            messages.success(request, f"Application marked as {decision}.")

    return redirect("companydashboard:index")


@login_required
@require_POST
def toggle_program_portal(request, program_id):
    mapping = UserCompanyMapping.objects.select_related("company").filter(user=request.user).first()
    if not mapping:
        messages.error(request, "Company account not found.")
        return redirect("companydashboard:index")

    program = get_object_or_404(
        InternshipProgram,
        id=program_id,
        company=mapping.company
    )

    # Flip True to False, or False to True
    program.is_open = not program.is_open
    program.save()

    status_label = "opened" if program.is_open else "closed"
    messages.success(request, f"Portal for '{program.title}' has been {status_label}.")

    return redirect("companydashboard:index")
