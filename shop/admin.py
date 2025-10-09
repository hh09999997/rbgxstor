from django.contrib import admin
from .models import Category, Product   # ✅ استيراد النماذج

# تسجيل النماذج داخل لوحة الإدارة
admin.site.register(Category)
admin.site.register(Product)
