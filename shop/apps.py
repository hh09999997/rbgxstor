from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _  # ✅ لدعم الترجمة إلى العربية

class ShopConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'shop'
    verbose_name = _("إدارة المتجر")  # ✅ سيظهر اسم التطبيق بالعربية في لوحة التحكم
