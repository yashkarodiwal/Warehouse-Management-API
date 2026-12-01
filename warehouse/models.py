
from django.db import models


class WarehouseLocation(models.Model):

    location_code = models.CharField(
        max_length=2,
        unique=True
    )

    is_occupied = models.BooleanField(
        default=False
    )

    def __str__(self):
        return self.location_code


class Pallet(models.Model):

    pallet_number = models.CharField(
        max_length=50,
        unique=True
    )

    barcode = models.CharField(
        max_length=100,
        unique=True
    )

    product_name = models.CharField(
        max_length=255
    )

    quantity = models.PositiveIntegerField()

    location = models.OneToOneField(
        WarehouseLocation,
        on_delete=models.PROTECT,
        related_name='pallet',
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.pallet_number