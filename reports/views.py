from django.shortcuts import render

def tracking(request):
    return render(request, 'reports/tracking.html')
