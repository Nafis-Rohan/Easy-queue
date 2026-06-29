from django.db import transaction
from apps.queue_app.models import Ticket, QueueHistory


def generate_ticket_number(queue):
    with transaction.atomic():
        last_ticket = (
            Ticket.objects.select_for_update()
            .filter(queue=queue)
            .order_by('-created_at')
            .first()
        )

        if last_ticket:
            last_number = int(last_ticket.ticket_number[1:])
            new_number = last_number + 1
        else:
            new_number = 1

        ticket_number = f"A{new_number:03d}"
        return ticket_number


def create_ticket(queue, customer_name, customer_phone=''):
    with transaction.atomic():
        ticket_number = generate_ticket_number(queue)
        ticket = Ticket.objects.create(
            queue=queue,
            ticket_number=ticket_number,
            customer_name=customer_name,
            customer_phone=customer_phone,
            status=Ticket.Status.WAITING
        )
        return ticket


def change_ticket_status(ticket, new_status, changed_by, counter=None):
    with transaction.atomic():
        old_status = ticket.status
        ticket.status = new_status
        if counter:
            ticket.counter = counter
        ticket.save()

        QueueHistory.objects.create(
            ticket=ticket,
            old_status=old_status,
            new_status=new_status,
            changed_by=changed_by
        )
        return ticket