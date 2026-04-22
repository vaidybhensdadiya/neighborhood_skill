from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'requester', 
                    'credits_offered', 'created_at']
    list_filter = ['status']
    search_fields = ['title']
