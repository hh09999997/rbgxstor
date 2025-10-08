from django.db import models
from django.utils.translation import gettext_lazy as _  # ✅ لدعم الترجمة للغة العربية


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name=_("اسم الفئة")  # ✅ سيظهر بالعربية في لوحة التحكم
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name=_("الوصف")  # ✅ سيظهر بالعربية
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _("فئة")          # ✅ الاسم المفرد
        verbose_name_plural = _("الفئات")  # ✅ الاسم الجمع



class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name=_("الفئة")  # ✅ سيظهر بالعربية
    )
    name = models.CharField(
        max_length=150,
        verbose_name=_("اسم المنتج")  # ✅ سيظهر بالعربية
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name=_("الوصف")  # ✅ سيظهر بالعربية
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_("السعر")  # ✅ سيظهر بالعربية
    )
    stock = models.PositiveIntegerField(
        default=0,
        verbose_name=_("المخزون")  # ✅ سيظهر بالعربية
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("تاريخ الإضافة")  # ✅ سيظهر بالعربية
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _("منتج")          # ✅ الاسم المفرد في لوحة التحكم
        verbose_name_plural = _("المنتجات")  # ✅ الاسم الجمع في لوحة التحكم
