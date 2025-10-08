"""
rbgx URL Configuration
----------------------
ملف إدارة المسارات العامة للمشروع.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),              # لوحة الإدارة
    path('accounts/', include('accounts.urls')),  # تطبيق الحسابات
    path('shop/', include('shop.urls')),          # تطبيق المتجر
    path('dashboard/', include('dashboard.urls')),# تطبيق لوحة التحكم
]

# إعدادات الملفات الثابتة والوسائط في بيئة التطوير
from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
