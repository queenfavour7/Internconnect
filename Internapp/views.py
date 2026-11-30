from django.shortcuts import render
from django.http.response import HttpResponse
from .models import department,Intern
# Create your views here.

def home(request):
    return render(request, 'index.html')

def works(request):
    return render(request, 'works.html')