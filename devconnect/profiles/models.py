from django.db import models
from django.conf import settings


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=100, blank=True)
    profile_pic = models.ImageField(upload_to="profile_pics/", blank=True, null=True)
    github_link = models.URLField(blank=True)

    def __str__(self):
        return f"{self.user.username}'s profile"
