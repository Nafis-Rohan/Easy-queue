from apps.queue_app.models import Queue, Ticket, QueueHistory


def get_all_queues():
    return Queue.objects.select_related('department').all()


def get_queue_by_id(queue_id):
    return Queue.objects.select_related('department').get(id=queue_id)


def get_active_queues():
    return Queue.objects.select_related('department').filter(is_active=True)


def get_tickets_by_queue(queue_id):
    return Ticket.objects.select_related('queue', 'counter').filter(queue_id=queue_id)


def get_waiting_tickets(queue_id):
    return Ticket.objects.select_related('queue', 'counter').filter(
        queue_id=queue_id,
        status=Ticket.Status.WAITING
    ).order_by('created_at')


def get_next_ticket(queue_id):
    return Ticket.objects.filter(
        queue_id=queue_id,
        status=Ticket.Status.WAITING
    ).order_by('created_at').first()


def get_ticket_history(ticket_id):
    return QueueHistory.objects.select_related('ticket', 'changed_by').filter(ticket_id=ticket_id)