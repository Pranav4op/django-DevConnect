from rest_framework import serializers
from .models import Profile
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ["bio", "location", "profile_pic", "github_link"]


class OwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username"]
