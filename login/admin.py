from django.contrib import admin
from .models import Studentprofile, companyprofile
# Register your models here.

@admin.register

class studentprofile(admin.ModelAdmin):
    list_display = ['user','major','end_date']
    search_fields = ['user','end_date']

@admin.register

class companyprofile(admin.ModelAdmin):
    list_display = ['company_name','website']
    search_fields =['company_name',]