from rest_framework.permissions import BasePermission


class IsPaymentOwnerOrAdmin(BasePermission):

    def has_object_permission(self, request, view, obj):

        return (
            request.user.is_staff
            or obj.borrowing.user_id == request.user.id
        )
