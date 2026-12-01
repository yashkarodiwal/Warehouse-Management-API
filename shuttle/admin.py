
from django.contrib import admin
from .models import Shuttle


@admin.register(Shuttle)
class ShuttleAdmin(admin.ModelAdmin):

    list_display = (
        'shuttle_id',
        'status',
        'battery_percentage',
    )

    list_filter = ('status',)