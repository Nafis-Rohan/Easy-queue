from rest_framework import serializers
from apps.queue_app.models import Queue, Ticket, QueueHistory


class QueueSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source='department.name', read_only=True)

    class Meta:
        model = Queue
        fields = ['id', 'name', 'department', 'department_name', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class TicketSerializer(serializers.ModelSerializer):
    queue_name = serializers.CharField(source='queue.name', read_only=True)
    counter_name = serializers.CharField(source='counter.name', read_only=True)

    class Meta:
        model = Ticket
        fields = ['id', 'ticket_number', 'queue', 'queue_name', 'customer_name', 'customer_phone', 'counter', 'counter_name', 'status', 'created_at', 'updated_at']
        read_only_fields = ['ticket_number', 'created_at', 'updated_at']


class QueueHistorySerializer(serializers.ModelSerializer):
    ticket_number = serializers.CharField(source='ticket.ticket_number', read_only=True)
    changed_by_username = serializers.CharField(source='changed_by.username', read_only=True)

    class Meta:
        model = QueueHistory
        fields = ['id', 'ticket', 'ticket_number', 'old_status', 'new_status', 'changed_by', 'changed_by_username', 'changed_at']
        read_only_fields = ['changed_at']