from django.db import models

class Section(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class ContentItem(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    section = models.ForeignKey(Section, on_delete=models.CASCADE, related_name='content_items')
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
