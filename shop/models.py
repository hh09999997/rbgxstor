from django.db import models
from django.utils.translation import gettext_lazy as _  # ✅ لدعم الترجمة للغة العربية


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name=_("اسم الفئة")
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name=_("الوصف")
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _("فئة")
        verbose_name_plural = _("الفئات")


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name=_("الفئة")
    )
    name = models.CharField(
        max_length=150,
        verbose_name=_("اسم المنتج")
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name=_("الوصف")
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_("السعر")
    )
    stock = models.PositiveIntegerField(
        default=0,
        verbose_name=_("المخزون")
    )
    # ✅ حقل الصورة الذي سيرفع إلى Cloudinary
    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True,
        verbose_name=_("صورة المنتج")
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("تاريخ الإضافة")
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _("منتج")
        verbose_name_plural = _("المنتجات")
