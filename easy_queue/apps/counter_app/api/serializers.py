from rest_framework import serializers
from apps.counter_app.models import Counter


class CounterSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source='department.name', read_only=True)

    class Meta:
        model = Counter
        fields = ['id', 'name', 'department', 'department_name', 'status', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']