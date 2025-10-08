from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractUser

# نموذج مستخدم مخصص لتوسيع نموذج Django الافتراضي
class User(AbstractUser):
    phone_number = models.CharField(max_length=15, blank=True, null=True, verbose_name="رقم الجوال")
    address = models.CharField(max_length=255, blank=True, null=True, verbose_name="العنوان")

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = "مستخدم"
        verbose_name_plural = "المستخدمون"
