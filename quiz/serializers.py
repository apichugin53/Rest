from django.utils.translation import gettext_lazy as _
from rest_framework import serializers

from quiz.models import Section, Question, Article


class SectionSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Section
        fields = ('title', 'description', 'created_at', 'updated_at', 'url')
        read_only_fields = ('created_at', 'updated_at', 'url')


class SectionListSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Section
        fields = ('title', 'created_at', 'updated_at', 'url')
        read_only_fields = ('created_at', 'updated_at', 'url')


class ArticleSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Article
        fields = ('title', 'body', 'section', 'created_at', 'updated_at', 'url')
        read_only_fields = ('created_at', 'updated_at', 'url')


class ArticleListSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Article
        fields = ('title', 'section', 'created_at', 'updated_at', 'url')
        read_only_fields = ('created_at', 'updated_at', 'url')


class QuestionSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Question
        fields = ('title', 'body', 'answer', 'article', 'url')
        read_only_fields = ('created_at', 'updated_at', 'url')
        extra_kwargs = {'answer': {'write_only': True}}


class QuestionAnswerSerializer(serializers.HyperlinkedModelSerializer):
    user_answer = serializers.CharField(label=_('Your answer'))
    result = serializers.BooleanField(read_only=True)

    class Meta:
        model = Question
        fields = ('title', 'body', 'user_answer', 'answer', 'result', 'url')
        read_only_fields = ('title', 'body', 'answer', 'result', 'url')
