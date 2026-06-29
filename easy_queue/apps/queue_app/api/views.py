from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from apps.queue_app.models import Queue, Ticket, QueueHistory
from apps.queue_app.services import create_ticket, change_ticket_status
from apps.queue_app.selectors import get_next_ticket, get_waiting_tickets
from apps.accounts.api.permissions import IsAdmin, IsAdminOrStaff
from .serializers import QueueSerializer, TicketSerializer, QueueHistorySerializer


class QueueViewSet(ModelViewSet):
    queryset = Queue.objects.select_related('department').all()
    serializer_class = QueueSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['department', 'is_active']
    search_fields = ['name']
    ordering_fields = ['created_at', 'name']

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdmin()]
        return [IsAuthenticated()]


class TicketViewSet(ModelViewSet):
    queryset = Ticket.objects.select_related('queue', 'counter').all()
    serializer_class = TicketSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'queue', 'counter']
    search_fields = ['customer_name', 'ticket_number']
    ordering_fields = ['created_at', 'status']

    def get_permissions(self):
        if self.action in ['destroy']:
            return [IsAdmin()]
        if self.action in ['serve', 'complete', 'skip', 'cancel']:
            return [IsAdminOrStaff()]
        return [IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        queue_id = request.data.get('queue')
        customer_name = request.data.get('customer_name')
        customer_phone = request.data.get('customer_phone', '')

        try:
            queue = Queue.objects.get(id=queue_id)
        except Queue.DoesNotExist:
            return Response({'error': 'Queue not found.'}, status=status.HTTP_404_NOT_FOUND)

        ticket = create_ticket(queue, customer_name, customer_phone)
        serializer = TicketSerializer(ticket)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'])
    def next(self, request):
        queue_id = request.query_params.get('queue')
        if not queue_id:
            return Response({'error': 'queue parameter is required.'}, status=status.HTTP_400_BAD_REQUEST)
        ticket = get_next_ticket(queue_id)
        if not ticket:
            return Response({'message': 'No waiting tickets.'}, status=status.HTTP_404_NOT_FOUND)
        return Response(TicketSerializer(ticket).data)

    @action(detail=False, methods=['get'])
    def waiting(self, request):
        queue_id = request.query_params.get('queue')
        if not queue_id:
            return Response({'error': 'queue parameter is required.'}, status=status.HTTP_400_BAD_REQUEST)
        tickets = get_waiting_tickets(queue_id)
        serializer = TicketSerializer(tickets, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def serve(self, request, pk=None):
        ticket = self.get_object()
        counter_id = request.data.get('counter')
        from apps.counter_app.models import Counter
        try:
            counter = Counter.objects.get(id=counter_id)
        except Counter.DoesNotExist:
            return Response({'error': 'Counter not found.'}, status=status.HTTP_404_NOT_FOUND)
        ticket = change_ticket_status(ticket, Ticket.Status.SERVING, request.user, counter)
        return Response(TicketSerializer(ticket).data)

    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        ticket = self.get_object()
        ticket = change_ticket_status(ticket, Ticket.Status.COMPLETED, request.user)
        return Response(TicketSerializer(ticket).data)

    @action(detail=True, methods=['post'])
    def skip(self, request, pk=None):
        ticket = self.get_object()
        ticket = change_ticket_status(ticket, Ticket.Status.SKIPPED, request.user)
        return Response(TicketSerializer(ticket).data)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        ticket = self.get_object()
        ticket = change_ticket_status(ticket, Ticket.Status.CANCELLED, request.user)
        return Response(TicketSerializer(ticket).data)


class QueueHistoryViewSet(ModelViewSet):
    queryset = QueueHistory.objects.select_related('ticket', 'changed_by').all()
    serializer_class = QueueHistorySerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['ticket', 'new_status']
    ordering_fields = ['changed_at']

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdmin()]
        return [IsAuthenticated()]