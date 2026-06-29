from django.contrib import admin
from .models import Counter


@admin.register(Counter)
class CounterAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'status', 'created_at']
    list_filter = ['status', 'department']
    search_fields = ['name']