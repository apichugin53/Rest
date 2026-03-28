from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from rest_framework.response import Response

from users.permissions import PermissionPerMethodMixin, IsOwnerUser, IsSuperAdminUser, IsNotOwnerUser, \
    CanChangeActiveStatus
from users.serializers import User, UsersCreateSerializer, UsersUpdateSerializer, UsersSerializer, \
    UsersStatusSerializer


class UserViewSet(PermissionPerMethodMixin, viewsets.ModelViewSet):
    queryset = User.objects.all()
    permission_classes = [IsAuthenticated]
    permission_classes_per_method = {
        'create': [AllowAny],
        'destroy': [IsSuperAdminUser, IsNotOwnerUser],
        'partial_update': [IsOwnerUser],
        'update': [IsOwnerUser],
        'status': [IsAdminUser],
        'set_status': [CanChangeActiveStatus],
    }

    def get_serializer_class(self):
        if self.action == 'create':
            return UsersCreateSerializer
        if self.action == 'update' or self.action == 'partial_update':
            return UsersUpdateSerializer
        if self.action == 'status' or self.action == 'set_status':
            return UsersStatusSerializer
        return UsersSerializer

    @action(detail=True, url_path='status', url_name='status')
    def status(self, request, *args, **kwargs):
        serializer = self.get_serializer(self.get_object())
        return Response(serializer.data)

    @status.mapping.post
    def set_status(self, request, *args, **kwargs):
        superuser_fields = ['is_superuser', 'is_staff']
        if (
                any([field in superuser_fields for field in request.data]) and
                not self.request.user.is_superuser
        ):
            raise PermissionDenied()
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
