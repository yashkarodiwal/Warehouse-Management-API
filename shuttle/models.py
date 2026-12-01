
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Shuttle(models.Model):

    class Status(models.TextChoices):
        IDLE = 'IDLE', 'Idle'
        BUSY = 'BUSY', 'Busy'
        MAINTENANCE = 'MAINTENANCE', 'Maintenance'

    shuttle_id = models.CharField(
        max_length=50,
        unique=True
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.IDLE
    )

    battery_percentage = models.PositiveSmallIntegerField(
        default=100,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100)
        ]
    )

    def __str__(self):
        return self.shuttle_id