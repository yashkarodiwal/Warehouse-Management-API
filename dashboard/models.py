
from django.db import models


class OccupancyHistory(models.Model):

    date = models.DateField(
        unique=True
    )

    occupied_count = models.PositiveSmallIntegerField()

    free_count = models.PositiveSmallIntegerField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return str(self.date)