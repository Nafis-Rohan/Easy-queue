from rest_framework.routers import DefaultRouter
from .views import QueueViewSet, TicketViewSet, QueueHistoryViewSet

router = DefaultRouter()
router.register(r'queues', QueueViewSet, basename='queue')
router.register(r'tickets', TicketViewSet, basename='ticket')
router.register(r'queue-history', QueueHistoryViewSet, basename='queue-history')

urlpatterns = router.urls