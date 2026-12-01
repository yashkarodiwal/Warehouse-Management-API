
from django.urls import path
from .views import ShuttleStatusView

urlpatterns = [
    path('status/', ShuttleStatusView.as_view()),
]