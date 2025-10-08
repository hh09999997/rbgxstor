from django.contrib import admin

# Register your models here.


from django.contrib import admin
from .models import ActivityLog

@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'action', 'timestamp')
    search_fields = ('user', 'action')
    list_filter = ('timestamp',)
    ordering = ('-timestamp',)
