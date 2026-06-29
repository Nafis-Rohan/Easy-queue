from django.db import models
from apps.common.models import TimeStampedModel


class Counter(TimeStampedModel):
    class Status(models.TextChoices):
        OPEN = 'OPEN', 'Open'
        CLOSED = 'CLOSED', 'Closed'

    name = models.CharField(max_length=100)
    department = models.ForeignKey(
        'department_app.Department',
        on_delete=models.CASCADE,
        related_name='counters'
    )
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.CLOSED)

    def __str__(self):
        return f"{self.name} ({self.department.name})"