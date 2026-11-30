from django.contrib import admin
from .models import company,StudentActivityLog,UserCompanyMapping,InternshipProgram
# Register your models here.

@admin.register(company)

class companyAdmin(admin.ModelAdmin):
    list_display = ['name','registration_number','created_at']
    search_fields = ['name','registration_number']

    def get_manager_user(self, obj):
        mapping = UserCompanyMapping.objects.filter(company=obj).first()
        return mapping.user.username if mapping else "No User Linked"
    get_manager_user.short_description = 'Account Username'
    
    def get_last_login(self, obj):
        mapping = UserCompanyMapping.objects.filter(company=obj).first()
        return mapping.user.last_login if mapping else None
    get_last_login.short_description = 'Last Login'
    

@admin.register(StudentActivityLog)

class StudentActivityLogAdmin(admin.ModelAdmin):
    list_display = ['company','user','activity_type','timestamp']
    search_fields = ['user','activity_type','timestamp']

@admin.register(UserCompanyMapping)
class UserCompanyMapping(admin.ModelAdmin):
    list_display = ['user','company']
    search_fields = ['company','user']


@admin.register(InternshipProgram)
class InternshipProgram(admin.ModelAdmin):
    list_display = ['title','state','requirements','available_slots','city','is_open','created_at']
    list_filter = ('is_open', 'state', 'created_at')
    search_fields = ['title','state','requirements','available_slots','is_open']

