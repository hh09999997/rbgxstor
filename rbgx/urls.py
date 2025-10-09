# ==============================================
# 🌐 ملف العناوين الرئيسي (URLs) لمشروع rbgx
# ==============================================

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# ----------------------------------------------
# 🗺️ تعريف روابط المشروع الأساسية
# ----------------------------------------------
urlpatterns = [
    # 🔑 لوحة الإدارة
    path('admin/', admin.site.urls),

    # 🏠 الصفحة الرئيسية - يتم جلبها من تطبيق dashboard
    path('', include('dashboard.urls')),

    # 👥 روابط الحسابات والمستخدمين
    path('accounts/', include('accounts.urls')),

    # 📦 روابط إضافية لاحقًا (مثلاً متجر المنتجات)
    # path('shop/', include('shop.urls')),
]

# ----------------------------------------------
# 🧩 ربط ملفات الوسائط (Media) والملفات الثابتة (Static)
# ----------------------------------------------
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
