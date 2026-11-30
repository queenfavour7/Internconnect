from django.urls import path
from . import views

app_name = "studentsdashboard"

urlpatterns = [
    path("", views.student_dashboard, name="student_dashboard"),
    path("apply/<int:program_id>/",views.apply_for_internship,name="apply_for_internship",),
    path("save/<int:program_id>/",views.toggle_saved_opportunity,name="toggle_saved_opportunity",),
]