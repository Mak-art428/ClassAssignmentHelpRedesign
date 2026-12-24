from django.shortcuts import render
from .models import Service

def home(request):
    return render(request, 'home.html')

def services(request):
    service_list = Service.objects.all()
    return render(request, 'services.html', {
        'services': service_list
    })
# Create your views here.
