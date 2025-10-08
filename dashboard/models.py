from django.db import models
from django.utils.translation import gettext_lazy as _  # ✅ لدعم الترجمة للغة العربية في لوحة التحكم

# 🧾 نموذج سجل النشاط في لوحة التحكم
class ActivityLog(models.Model):
    action = models.CharField(
        max_length=255,
        verbose_name=_("النشاط")  # ✅ سيظهر هذا الاسم في لوحة الإدارة بالعربية
    )
    user = models.CharField(
        max_length=100,
        verbose_name=_("المستخدم")  # ✅ سيظهر بالعربية
    )
    timestamp = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("التاريخ والوقت")  # ✅ سيظهر بالعربية
    )

    def __str__(self):
        return f"{self.user} - {self.action}"

    class Meta:
        verbose_name = _("سجل النشاط")           # ✅ الاسم المفرد في لوحة التحكم
        verbose_name_plural = _("سجلات النشاط")  # ✅ الاسم الجمع في لوحة التحكم
