from django.db import models

# Create your models here.


from django.db import models

class ActivityLog(models.Model):
    action = models.CharField(max_length=255, verbose_name="النشاط")
    user = models.CharField(max_length=100, verbose_name="المستخدم")
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name="التاريخ والوقت")

    def __str__(self):
        return f"{self.user} - {self.action}"

    class Meta:
        verbose_name = "سجل النشاط"
        verbose_name_plural = "سجلات النشاط"
