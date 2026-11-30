from django.contrib import admin
from .models import Student,InternshipApplication,SavedOpportunity,StudentNotification
# Register your models here.

@admin.register(Student)

class StudentAdmin(admin.ModelAdmin):
    list_display = ['user','profile_picture','student_id','enrollment_date']
    search_fields = ['user','profile_picture','student_id',]

@admin.register(InternshipApplication)

class InternshipApplicationAdmin(admin.ModelAdmin):
    list_display = ['student', 'program','status','applied_at']
    search_fields = ['student','program','applied_at']

@admin.register(SavedOpportunity)

class SavedOpportunityAdmin(admin.ModelAdmin):
    list_display = ['student','program','saved_at']
    search_fields = ['program','saved_at','']

@admin.register(StudentNotification)

class StudentNotificationAdmin(admin.ModelAdmin):
    list_display = ['student', 'message', 'is_read', 'created_at']
    search_fields = ['message','is_read', 'created_at']