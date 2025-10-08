from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _  # لدعم الترجمة إلى العربية

class DashboardConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'dashboard'
    verbose_name = _("لوحة التحكم")  # ✅ الاسم الذي سيظهر في لوحة الإدارة بالعربية
