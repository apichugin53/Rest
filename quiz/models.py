from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _


class AuditMixin(models.Model):
    created_at = models.DateTimeField(verbose_name=_('created'), auto_now_add=True)
    updated_at = models.DateTimeField(verbose_name=_('updated'), blank=True, null=True)

    class Meta:
        abstract = True

    def save(
            self,
            *,
            force_insert=False,
            force_update=False,
            using=None,
            update_fields=None,
    ):
        if not self._state.adding:
            self.updated_at = timezone.now()
        super().save(
            force_insert=force_insert,
            force_update=force_update,
            using=using,
            update_fields=update_fields
        )


class Section(AuditMixin, models.Model):
    title = models.CharField(verbose_name=_('title'), max_length=255, unique=True)
    description = models.TextField(verbose_name=_('description'), blank=True, null=True)

    class Meta:
        verbose_name = _('section')
        verbose_name_plural = _('sections')

    def __str__(self):
        return self.title


class Article(AuditMixin, models.Model):
    title = models.CharField(verbose_name=_('title'), max_length=255, unique=True)
    body = models.TextField(verbose_name=_('content'))
    section = models.ForeignKey(Section, verbose_name=_('section'), on_delete=models.CASCADE)

    class Meta:
        verbose_name = _('article')
        verbose_name_plural = _('articles')

    def __str__(self):
        return self.title


class Question(AuditMixin, models.Model):
    title = models.CharField(verbose_name=_('title'), max_length=255)
    body = models.TextField(verbose_name=_('question'))
    answer = models.TextField(verbose_name=_('answer'))
    article = models.ForeignKey(Article, verbose_name=_('related article'), on_delete=models.CASCADE)

    class Meta:
        verbose_name = _('question')
        verbose_name_plural = _('questions')

    def __str__(self):
        return self.title
