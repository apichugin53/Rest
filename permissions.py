from rest_framework import permissions

class IsCreatorOrReadOnly(permissions.BasePermission):
    """
    Разрешает доступ только создателю теста для редактирования/удаления.
    Для остальных — только чтение.
    """

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.created_by == request.user
