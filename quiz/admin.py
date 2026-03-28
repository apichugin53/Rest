from django.contrib import admin

from quiz.models import Section, Article, Question


class SectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('title',)


class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'section', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('title',)


class QuestionAdmin(admin.ModelAdmin):
    list_display = ('title', 'article', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('title', )


admin.site.register(Section, SectionAdmin)
admin.site.register(Article, ArticleAdmin)
admin.site.register(Question, QuestionAdmin)
