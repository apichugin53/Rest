from rest_framework import viewsets
from .models import Section, ContentItem
from .serializers import SectionSerializer, ContentItemSerializer
from .permissions import IsAdminOrReadOnly
from .pagination import StandardResultsSetPagination

class SectionViewSet(viewsets.ModelViewSet):
    queryset = Section.objects.all()
    serializer_class = SectionSerializer
    permission_classes = [IsAdminOrReadOnly]
    pagination_class = StandardResultsSetPagination

class ContentItemViewSet(viewsets.ModelViewSet):
    queryset = ContentItem.objects.all()
    serializer_class = ContentItemSerializer
    permission_classes = [IsAdminOrReadOnly]
    pagination_class = StandardResultsSetPagination
