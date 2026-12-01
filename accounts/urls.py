
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    CustomLoginView,
    UserListCreateView,
    UserDetailView
)


urlpatterns = [
    path('login/', CustomLoginView.as_view(), name='login'),

    path(
        'token/refresh/',
        TokenRefreshView.as_view(),
        name='token_refresh'
    ),

    path(
        'users/',
        UserListCreateView.as_view(),
        name='user-list-create'
    ),

    path(
        'users/<int:pk>/',
        UserDetailView.as_view(),
        name='user-detail'
    ),
]