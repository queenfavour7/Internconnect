from django.contrib import admin
from .models import ActivityLog

# Register your models here.

@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'role', 'user', 'action', 'ip_address')
    list_filter = ('role', 'timestamp')
    search_fields = ('user__username', 'user__email', 'action')
    readonly_fields = ('user', 'role', 'action', 'ip_address', 'timestamp')

    # Prevents anyone (even admins) from manually faking logs
    def has_add_permission(self, request):
        return False
