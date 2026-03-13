from rest_framework import viewsets
from .models import Test
from .serializers import TestSerializer
from .permissions import IsCreatorOrReadOnly
from .pagination import TestPagination

class TestViewSet(viewsets.ModelViewSet):
    queryset = Test.objects.filter(is_active=True)
    serializer_class = TestSerializer
    permission_classes = [IsCreatorOrReadOnly]
    pagination_class = TestPagination

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def get_queryset(self):
        """
        Фильтрация: активные тесты + если пользователь — создатель,
        показывать и неактивные.
        """
        user = self.request.user
        if user.is_authenticated:
            return Test.objects.filter(
                models.Q(is_active=True) |
                models.Q(created_by=user)
            )
        return Test.objects.filter(is_active=True)
