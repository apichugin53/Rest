from rest_framework import permissions


class PermissionPerMethodMixin:
    def check_permissions(self, request):
        try:
            handler = getattr(self, request.method.lower())
        except AttributeError:
            handler = None

        if (
                handler and
                hasattr(self, 'permission_classes_per_method') and
                self.permission_classes_per_method.get(handler.__name__)
        ):
            self.permission_classes = self.permission_classes_per_method.get(handler.__name__)

        super().check_permissions(request)


class IsOwnerUser(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return bool(request.user and request.user == obj)


class IsNotOwnerUser(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return bool(request.user and request.user != obj)


class IsSuperAdminUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_superuser)


class CanChangeActiveStatus(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        actor = request.user
        return bool(actor != obj and actor.is_staff and
                    (actor.is_superuser or not obj.is_superuser))
