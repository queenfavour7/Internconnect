from django.urls import path, include
from django.contrib.auth import views as auth_views
from .import views

app_name = 'login'
urlpatterns = [  
    path('login/', views.login_view, name='login'), 
    path('password-reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path("logout/", views.logout_view, name="logout"),
]