from django.contrib import admin
from .models import Queue, Ticket, QueueHistory


@admin.register(Queue)
class QueueAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'is_active', 'created_at']
    list_filter = ['is_active', 'department']
    search_fields = ['name']


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['ticket_number', 'queue', 'customer_name', 'counter', 'status', 'created_at']
    list_filter = ['status', 'queue']
    search_fields = ['ticket_number', 'customer_name']


@admin.register(QueueHistory)
class QueueHistoryAdmin(admin.ModelAdmin):
    list_display = ['ticket', 'old_status', 'new_status', 'changed_by', 'changed_at']