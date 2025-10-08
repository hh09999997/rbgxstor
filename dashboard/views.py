from django.shortcuts import render

# Create your views here.

from django.shortcuts import render

def home(request):
    """عرض الصفحة الرئيسية"""
    return render(request, 'home.html')
