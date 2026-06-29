from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from apps.counter_app.models import Counter
from apps.accounts.api.permissions import IsAdmin, IsAdminOrStaff
from .serializers import CounterSerializer


class CounterViewSet(ModelViewSet):
    queryset = Counter.objects.select_related('department').all()
    serializer_class = CounterSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdmin()]
        return [IsAuthenticated()]