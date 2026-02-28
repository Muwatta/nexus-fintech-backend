from rest_framework.permissions import BasePermission

class IsOwner(BasePermission):
    """
    Only allow owners to access their bank account.
    """
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user