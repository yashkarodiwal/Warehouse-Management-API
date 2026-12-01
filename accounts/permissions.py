
from rest_framework.permissions import BasePermission


class IsAdmin(BasePermission):
    message = "Only administrators can perform this action."

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == "ADMIN"
        )


class IsTechnicianOrAdmin(BasePermission):
    message = "Only technicians and administrators can perform this action."

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role in ["TECHNICIAN", "ADMIN"]
        )


class IsWarehouseViewer(BasePermission):
    message = "You do not have permission to view warehouse data."

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role in [
                "ADMIN",
                "AUDITOR",
                "TECHNICIAN"
            ]
        )


class IsAdminOrAuditor(BasePermission):
    message = "Only administrators and auditors can access this dashboard."

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role in ["ADMIN", "AUDITOR"]
        )