
from django.contrib import admin
from .models import WarehouseLocation, Pallet


@admin.register(WarehouseLocation)
class WarehouseLocationAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'location_code',
        'is_occupied',
    )

    list_filter = ('is_occupied',)

    search_fields = ('location_code',)


@admin.register(Pallet)
class PalletAdmin(admin.ModelAdmin):

    list_display = (
        'pallet_number',
        'barcode',
        'product_name',
        'quantity',
        'location',
        'created_at',
    )

    search_fields = (
        'pallet_number',
        'barcode',
        'product_name',
    )