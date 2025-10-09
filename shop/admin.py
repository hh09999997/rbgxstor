from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")  # الأعمدة المعروضة في الجدول
    search_fields = ("name",)               # البحث باسم الفئة
    ordering = ("name",)                    # ترتيب الفئات أبجديًا
    fieldsets = (
        (None, {
            "fields": ("name", "description")
        }),
    )
    class Meta:
        verbose_name = "فئة"
        verbose_name_plural = "الفئات"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "stock", "created_at")  # عرض بيانات المنتج
    list_filter = ("category", "created_at")   # فلترة حسب الفئة أو تاريخ الإضافة
    search_fields = ("name", "description")    # البحث داخل المنتجات
    ordering = ("-created_at",)                # ترتيب تنازلي حسب تاريخ الإضافة
    readonly_fields = ("created_at",)          # جعل التاريخ للعرض فقط
    fieldsets = (
        ("معلومات عامة", {
            "fields": ("category", "name", "description", "price", "stock", "image")
        }),
        ("التواريخ", {
            "fields": ("created_at",),
        }),
    )

    class Meta:
        verbose_name = "منتج"
        verbose_name_plural = "المنتجات"
