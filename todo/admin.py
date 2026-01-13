from django.contrib import admin
from .models import Task

class TaskAdmin(admin.ModelAdmin):
    # Added 'user' and 'created_by_admin' to the list view
    list_display = ('task', 'user', 'is_completed', 'created_by_admin', 'updated_at')
    list_filter = ('is_completed', 'created_by_admin', 'user')
    search_fields = ('task', 'user__username')

admin.site.register(Task, TaskAdmin)