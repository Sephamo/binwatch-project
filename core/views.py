from django.shortcuts import render

def landing(request):
    return render(request, 'core/landing.html')

def dashboard(request):
    return render(request, 'core/dashboard.html')