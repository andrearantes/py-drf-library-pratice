from rest_framework.permissions import BasePermission


class IsAuthenticatedBorrowing(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user
            and request.user.is_authenticated
        )


class IsOwnerOrAdmin(BasePermission):

    def has_object_permission(self, request, view, obj):

        return (
            request.user.is_staff
            or obj.user_id == request.user.id
        )
