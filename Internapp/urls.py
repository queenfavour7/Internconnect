from django.urls import path, include
from .import views
# Import the views file from the current directory

app_name = 'Internapp'
urlpatterns = [
    path('', views.home, name='index.html'),
    path('works/', views.works, name='works'),
]