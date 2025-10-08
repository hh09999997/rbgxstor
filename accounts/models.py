from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _  # ✅ لدعم اللغة العربية في لوحة التحكم

# 🧍‍♂️ نموذج مستخدم مخصص لتوسيع نموذج Django الافتراضي
class User(AbstractUser):
    phone_number = models.CharField(
        max_length=15,
        blank=True,
        null=True,
        verbose_name=_("رقم الجوال")  # ✅ سيظهر بالعربية في لوحة التحكم
    )
    address = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name=_("العنوان")  # ✅ سيظهر بالعربية في لوحة التحكم
    )

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = _("مستخدم")          # ✅ اسم النموذج المفرد في لوحة التحكم
        verbose_name_plural = _("المستخدمون")  # ✅ الاسم الجمع في لوحة التحكم
