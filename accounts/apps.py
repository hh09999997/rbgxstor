from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _  # لإضافة دعم الترجمة

class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'
    verbose_name = _("إدارة المستخدمين")  # ✅ الاسم الذي سيظهر بالعربية في لوحة التحكم
