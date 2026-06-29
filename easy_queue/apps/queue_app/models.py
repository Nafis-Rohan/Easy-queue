from django.db import models
from apps.common.models import TimeStampedModel


class Queue(TimeStampedModel):
    name = models.CharField(max_length=100)
    department = models.ForeignKey(
        'department_app.Department',
        on_delete=models.CASCADE,
        related_name='queues'
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.department.name})"


class Ticket(TimeStampedModel):
    class Status(models.TextChoices):
        WAITING = 'WAITING', 'Waiting'
        SERVING = 'SERVING', 'Serving'
        COMPLETED = 'COMPLETED', 'Completed'
        SKIPPED = 'SKIPPED', 'Skipped'
        CANCELLED = 'CANCELLED', 'Cancelled'

    ticket_number = models.CharField(max_length=20)
    queue = models.ForeignKey(
        Queue,
        on_delete=models.CASCADE,
        related_name='tickets'
    )
    customer_name = models.CharField(max_length=100)
    customer_phone = models.CharField(max_length=20, blank=True)
    counter = models.ForeignKey(
        'counter_app.Counter',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='tickets'
    )
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.WAITING)

    def __str__(self):
        return f"{self.ticket_number} - {self.customer_name} ({self.status})"


class QueueHistory(models.Model):
    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name='history'
    )
    old_status = models.CharField(max_length=20)
    new_status = models.CharField(max_length=20)
    changed_by = models.ForeignKey(
        'accounts.User',
        on_delete=models.SET_NULL,
        null=True,
        related_name='queue_history'
    )
    changed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ticket.ticket_number}: {self.old_status} → {self.new_status}"