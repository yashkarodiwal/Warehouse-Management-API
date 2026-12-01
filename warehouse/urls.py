
from django.urls import path
from .views import (
    WarehouseLocationListView,
    LoadPalletView,
    UnloadPalletView
)

urlpatterns = [
    path('locations/', WarehouseLocationListView.as_view()),
    path('load/', LoadPalletView.as_view()),
    path('unload/', UnloadPalletView.as_view()),
]