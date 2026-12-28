import random
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from django.contrib import messages
from django.contrib.auth import get_user_model
from .models import Studentprofile, companyprofile
from companydashboard.models import company, UserCompanyMapping
from studentsdashboard.models import Student
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout, get_user_model
from django.contrib.auth.decorators import login_required
from django.db import transaction

# Import profiles from current app

User = get_user_model()

def login_view(request):
    """
    Portal handler supporting login and registration for both companies and students.
    """
    # Redirect already logged-in users using your custom boolean flags
    if request.user.is_authenticated:
        if request.user.is_company:
            return redirect('companydashboard:index')
        elif request.user.is_student:
            return redirect('studentsdashboard:student_dashboard')

    if request.method == 'POST':
        action = request.POST.get('form_action')        # "signup" or "login"
        account_type = request.POST.get('account_type')  # "company" or "student"
        email = request.POST.get('email')
        password = request.POST.get('password')

        # --- HANDLE LOG IN ---
        if action == 'login':
            try:
                user_obj = User.objects.filter(email__iexact=email).first()
                if user_obj.check_password(password):
                    auth_login(request, user_obj, backend='django.contrib.auth.backends.ModelBackend')
                    messages.success(request, "Logged in successfully!")
                    
                    # Route based on the user's actual saved role in the database
                    if user_obj.is_company:
                        return redirect('companydashboard:index')
                    elif user_obj.is_student:
                        return redirect('studentsdashboard:student_dashboard')
                else:
                    messages.error(request, "Incorrect password. Please try again.")
            except User.DoesNotExist:
                messages.error(request, "No account found with that email address.")

        # --- HANDLE SIGN UP / ACCOUNT CREATION ---
        elif action == 'signup':
            if User.objects.filter(email=email).exists():
                messages.error(request, "An account with this email already exists.")
                return render(request, "login.html")

            # Create a clean username out of the email (fixed indexing )
            base_username = email.split('@') [0]
            username = base_username
            while User.objects.filter(username=username).exists():
                username = f"{base_username}{random.randint(10, 99)}"

            # A. COMPANY SIGNUP
            if account_type == 'company':
                company_name = request.POST.get('company_name')
                website = request.POST.get('website', '')
                
                if not company_name:
                    messages.error(request, "Please enter your company name.")
                    return render(request, "login.html")

                if company.objects.filter(name=company_name).exists():
                    messages.error(request, "This company name is already registered.")
                    return render(request, "login.html")

                # 1. Create base user with is_company=True
                new_user = User.objects.create_user(
                    username=username, 
                    email=email, 
                    password=password,
                    is_company=True
                )
                
                # 2. Create companyprofile in login app
                companyprofile.objects.create(
                    user=new_user,
                    company_name=company_name,
                    website=website
                )

                # 3. Create company and mapping in companydashboard app
                new_company = company.objects.create(name=company_name)
                UserCompanyMapping.objects.create(user=new_user, company=new_company)
                
                # 4. Log in and redirect
                auth_login(request, new_user)
                messages.success(request, "Company account registered successfully!")
                return redirect('companydashboard:index')

            # B. STUDENT SIGNUP
            elif account_type == 'student':
                full_name = request.POST.get('full_name', '')
                course = request.POST.get('course', 'Undeclared')
                # Reads end_date if in form, otherwise defaults to 2026
                end_date = request.POST.get('end_date') or 2026 

                # 1. Create base user with is_student=True (saving full_name in first_name)
                new_user = User.objects.create_user(
                    username=username, 
                    email=email, 
                    password=password,
                    first_name=full_name,
                    is_student=True
                )

                # 2. Create Studentprofile matching your exact model fields
                Studentprofile.objects.create(
                    user=new_user,
                    major=course,
                    end_date=int(end_date)
                )

                # 3. Log in and redirect
                auth_login(request, new_user, backend='django.contrib.auth.backends.ModelBackend')
                messages.success(request, "Student account registered successfully!")
                return redirect('studentsdashboard:student_dashboard')
            
    return render(request, "login/login.html")

def google_login_redirect(request):
    user = request.user
    if getattr(user, 'is_company', False):
        return redirect('companydashboard:index')
    elif getattr(user, 'is_student', False):
        return redirect('studentsdashboard:student_dashboard')
    else:
        return redirect('login:choose_role')

def choose_role_view(request):
    # If the user already has a role, send them straight to their dashboard
    if getattr(request.user, 'is_company', False):
        return redirect('companydashboard:index')
    elif getattr(request.user, 'is_student', False):
        return redirect('studentsdashboard:student_dashboard')

    if request.method == 'POST':
        role = request.POST.get('role')
        user = request.user

        with transaction.atomic():
            if role == 'student':
                user.is_student = True
                user.save()
                Studentprofile.objects.get_or_create(
                    user=user,
                    defaults={'major': 'Undeclared', 'end_date': 2026}
                )
                return redirect('studentsdashboard:student_dashboard')

            elif role == 'company':
                company_name = user.get_full_name() or user.username
                companyprofile.objects.get_or_create(
                    user=user,
                    defaults={'company_name': company_name}
                )
                new_company, _ = company.objects.get_or_create(name=company_name)
                UserCompanyMapping.objects.get_or_create(
                    user=user,
                    defaults={'company': new_company}
                )
                user.is_company = True
                user.save()
                return redirect('companydashboard:index')

    return render(request, 'choose_role.html')


def logout_view(request):
    auth_logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('login:login')
