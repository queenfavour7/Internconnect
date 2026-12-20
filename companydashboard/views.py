import json
from datetime import datetime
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

    # --- LOAD EXISTING PROGRAMS, APPLICANTS & GROWTH ANALYTICS ---
    current_year = datetime.now().year
    if company_profile:
        programs = InternshipProgram.objects.filter(company=company_profile).order_by("-created_at")
        applications = InternshipApplication.objects.filter(program__company=company_profile).select_related("student__user", "program")

        # Stats cards
        total_programs = programs.count()
        open_programs = programs.filter(is_open=True).count()
        total_applicants = applications.count()
        accepted_applicants = applications.filter(status="accepted").count()

        # Analytics years (always include current_year)
        years_qs = applications.dates("applied_at", "year", order="DESC")
        analytics_years = sorted(list({d.year for d in years_qs} | {current_year}), reverse=True)

        analytics_data = {}
        for yr in analytics_years:
            yr_apps = applications.filter(applied_at__year=yr)
            prev_yr_apps = applications.filter(applied_at__year=yr - 1)

            yr_total = yr_apps.count()
            prev_total = prev_yr_apps.count()
            yr_accepted = yr_apps.filter(status="accepted").count()

            # Monthly counts for Jan (1) through Dec (12)
            monthly_total = [yr_apps.filter(applied_at__month=m).count() for m in range(1, 13)]
            monthly_accepted = [yr_apps.filter(applied_at__month=m, status="accepted").count() for m in range(1, 13)]

            # Year-over-Year Growth Percentage
            if prev_total > 0:
                growth_pct = round(((yr_total - prev_total) / prev_total) * 100, 1)
            elif yr_total > 0:
                growth_pct = 100.0
            else:
                growth_pct = 0.0

            # Acceptance Progress Percentage
            acceptance_rate = round((yr_accepted / yr_total) * 100, 1) if yr_total > 0 else 0.0

            analytics_data[str(yr)] = {
                "monthly_total": monthly_total,
                "monthly_accepted": monthly_accepted,
                "total": yr_total,
                "accepted": yr_accepted,
                "growth_pct": growth_pct,
                "acceptance_rate": acceptance_rate,
            }
    else:
        programs = []
        applications = []
        total_programs = 0
        open_programs = 0
        total_applicants = 0
        accepted_applicants = 0
        analytics_years = [current_year]
        analytics_data = {
            str(current_year): {
                "monthly_total": [0] * 12,
                "monthly_accepted": [0] * 12,
                "total": 0,
                "accepted": 0,
                "growth_pct": 0.0,
                "acceptance_rate": 0.0,
            }
        }

    context = {
        "company_name": company_name,
        "company_profile": company_profile,
        "programs": programs,
        "applications": applications,
        "total_programs": total_programs,
        "open_programs": open_programs,
        "total_applicants": total_applicants,
        "accepted_applicants": accepted_applicants,
        "analytics_years": analytics_years,
        "current_year": current_year,
        "analytics_data_json": json.dumps(analytics_data),
    }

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
    """
    Toggles an internship program's portal between Open and Closed.
    """
    mapping = UserCompanyMapping.objects.select_related("company").filter(user=request.user).first()
    if not mapping:
        messages.error(request, "Company account not found.")
        return redirect("companydashboard:index")

    program = get_object_or_404(
        InternshipProgram,
        id=program_id,
        company=mapping.company
    )

    program.is_open = not program.is_open
    program.save()

    status_label = "opened" if program.is_open else "closed"
    messages.success(request, f"Portal for '{program.title}' has been {status_label}.")

    return redirect("companydashboard:index")
