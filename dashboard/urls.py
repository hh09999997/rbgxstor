from django.urls import path

urlpatterns = [
    # لاحقاً: path('', views.dashboard_home, name='dashboard_home'),
]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # الصفحة الرئيسية
]
