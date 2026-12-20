from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.urls import path, include, reverse_lazy
from . import views

app_name = 'login'
urlpatterns = [  
      path('login/', views.login_view, name='login'),
    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            success_url=reverse_lazy('login:password_reset_done')
        ),
        name='password_reset'
    ),
    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(),
        name='password_reset_done'
    ),
    path(
        'password-reset-confirm/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            success_url=reverse_lazy('login:password_reset_complete')
        ),
        name='password_reset_confirm'
    ),
    path(
        'password-reset-complete/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='password_reset_successful.html'
        ),
        name='password_reset_complete'
    ),
    path("logout/", views.logout_view, name="logout"),
    path('google-redirect/', views.google_login_redirect, name='google_redirect'),
    path('choose-role/', views.choose_role_view, name='choose_role'),

]