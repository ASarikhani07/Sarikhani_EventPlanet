
from rest_framework.permissions import BasePermission


class IsParticipant(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == "participant"
        )


class IsOrganizer(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == "organizer"
        )
