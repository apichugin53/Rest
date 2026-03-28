from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response

from quiz.models import Section, Question, Article
from quiz.serializers import SectionListSerializer, SectionSerializer, ArticleSerializer, QuestionSerializer, \
    QuestionAnswerSerializer, ArticleListSerializer
from users.permissions import PermissionPerMethodMixin


class BaseViewSet(PermissionPerMethodMixin, viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    permission_classes_per_method = {
        'create': [IsAdminUser],
        'update': [IsAdminUser],
        'partial_update': [IsAdminUser],
        'destroy': [IsAdminUser],
    }


class SectionViewSet(BaseViewSet):
    queryset = Section.objects.all()

    def get_serializer_class(self):
        if self.action == 'list':
            return SectionListSerializer
        return SectionSerializer


class ArticleViewSet(BaseViewSet):
    queryset = Article.objects.all()

    def get_serializer_class(self):
        if self.action == 'list':
            return ArticleListSerializer
        return ArticleSerializer


class QuestionViewSet(BaseViewSet):
    queryset = Question.objects.all()

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve', 'create', 'update', 'partial_update']:
            return QuestionSerializer
        return QuestionAnswerSerializer

    def post(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        user_answer = serializer.validated_data['user_answer'].strip().lower()
        answer = instance.answer.strip().lower()
        result = answer == user_answer
        setattr(instance, 'user_answer', serializer.validated_data['user_answer'])
        setattr(instance, 'result', result)
        return Response(serializer.data)
