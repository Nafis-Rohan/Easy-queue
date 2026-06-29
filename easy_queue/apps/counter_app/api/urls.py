from rest_framework.routers import DefaultRouter
from .views import CounterViewSet

router = DefaultRouter()
router.register(r'counters', CounterViewSet, basename='counter')

urlpatterns = router.urls