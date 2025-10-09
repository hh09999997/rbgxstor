from django.contrib import admin

# Register your models here.


from django.contrib import admin
from .models import Category, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock', 'created_at')
    list_filter = ('category',)
    search_fields = ('name', 'category__name')
    ordering = ('-created_at',)


from django.contrib import admin
from .models import Category, Product

admin.site.register(Category)
admin.site.register(Product)

from django.contrib import admin
from .models import Category, Product   # ✅ استيراد النماذج

# تسجيل النماذج داخل لوحة الإدارة
admin.site.register(Category)
admin.site.register(Product)
