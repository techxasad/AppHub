from rest_framework import permissions

class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow admins to edit or delete objects.
    Non-admin users can only read objects.
    """

    def has_permission(self, request, view):
        # Allow read-only access for non-admin users
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Allow write access only for admin users
        return request.user.is_authenticated and request.user.userprofile.is_admin