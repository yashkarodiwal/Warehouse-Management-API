
from django.urls import path
from .views import DashboardSummaryView, OccupancyHistoryView

urlpatterns = [
    path('summary/', DashboardSummaryView.as_view()),
    path('history/', OccupancyHistoryView.as_view()),
]