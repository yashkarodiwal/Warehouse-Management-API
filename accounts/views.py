
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.permissions import AllowAny
from rest_framework import generics
from rest_framework.exceptions import ValidationError
from django.contrib.auth import get_user_model

from .serializers import (
    CustomTokenObtainPairSerializer,
    UserManagementSerializer
)
from .permissions import IsAdmin


User = get_user_model()


class CustomLoginView(TokenObtainPairView):

    serializer_class = CustomTokenObtainPairSerializer
    permission_classes = [AllowAny]


class UserListCreateView(generics.ListCreateAPIView):

    serializer_class = UserManagementSerializer
    permission_classes = [IsAdmin]

    def get_queryset(self):
        return User.objects.filter(
            is_superuser=False
        ).order_by('id')


class UserDetailView(generics.RetrieveUpdateAPIView):

    serializer_class = UserManagementSerializer
    permission_classes = [IsAdmin]

    def get_queryset(self):
        return User.objects.filter(
            is_superuser=False
        )

    def perform_update(self, serializer):
        target_user = self.get_object()

        if target_user.id == self.request.user.id:
            changes = serializer.validated_data

            if changes.get('is_active') is False:
                raise ValidationError(
                    "You cannot deactivate your own account."
                )

            if (
                'role' in changes
                and changes['role'] != 'ADMIN'
            ):
                raise ValidationError(
                    "You cannot change your own administrator role."
                )

        serializer.save()