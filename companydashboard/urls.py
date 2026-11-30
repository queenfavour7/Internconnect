from django.contrib.auth import views as auth_views
from django.urls import path, include
from .import views

app_name = 'companydashboard'

urlpatterns = [
    path('',views.company_view,name='index'),
    path('application/<int:application_id>/decision/', views.update_application_status, name='update_application_status'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/auth/login/'), name='logout'),
    path('program/<int:program_id>/toggle/', views.toggle_program_portal, name='toggle_program_portal'),
]
