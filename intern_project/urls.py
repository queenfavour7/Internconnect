"""
URL configuration for intern_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from studentsdashboard.views import auth_callback_redirect
from django.contrib.auth import views as auth_views
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Internapp.urls')),
    # Google Login URLs (django-allauth)
    path('accounts/', include('allauth.urls')),
    path('privacy-policy/', TemplateView.as_view(template_name='privacy.html'), name='privacy_policy'),
    # Forgot Password URLs (Built-in Django)
    path('password-reset/', 
         auth_views.PasswordResetView.as_view(template_name='password_reset.html'), 
         name='password_reset'),
    path('password-reset/done/', 
         auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'), 
         name='password_reset_done'),
    path('password-reset-confirm/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'), 
         name='password_reset_confirm'),
    path('password-reset-complete/',auth_views.PasswordResetCompleteView.as_view(
        template_name='password_reset_successful.html'
    ),
    name='password_reset_complete'
),


    path('auth/', include(('login.urls', 'login'), namespace='login')),
    path('companydashboard/', include('companydashboard.urls')),
    path('auth-callback/', auth_callback_redirect, name='auth_callback'), 
    path('studentsdashboard/', include('studentsdashboard.urls', namespace='studentsdashboard')),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)