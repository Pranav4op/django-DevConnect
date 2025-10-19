from django.db import models
from projects.models import Tag
from django.conf import settings

# from django.contrib.auth import get_user_model
# User = get_user_model()


class BlogPost(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField(null=False, blank=False)
    tags = models.ManyToManyField(Tag, blank=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    is_public = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} by {self.author}"
