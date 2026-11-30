from django.apps import AppConfig


class CompanydashboardConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'companydashboard'
    
    def ready(self):
        # This imports your signals when Django starts up
        import companydashboard.signals  
