from rest_framework import serializers
from .models import BlogPost
from projects.models import Tag
from profiles.serializers import OwnerSerializer
from projects.serializers import TagSerializer
from django.contrib.auth import get_user_model

User = get_user_model()


class BlogPostSerializer(serializers.ModelSerializer):
    author = OwnerSerializer(read_only=True)
    tags = TagSerializer(many=True)

    class Meta:
        model = BlogPost
        fields = [
            "title",
            "content",
            "tags",
            "author",
            "is_public",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["author", "created_at"]

    def validate_title(self, value):
        if len(value) < 5:
            raise serializers.ValidationError(
                "Title must be at least 5 characters long."
            )
        return value

    def create(self, validated_data):
        tags_data = validated_data.pop("tags", [])
        blog = BlogPost.objects.create(**validated_data)
        tag_objs = []
        for tag in tags_data:
            tag_obj, _ = Tag.objects.get_or_create(name=tag["name"])
            tag_objs.append(tag_obj)
        blog.tags.set(tag_objs)
        return blog

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            if attr != "tags":
                setattr(instance, attr, value)
        instance.save()
        if "tags" in validated_data:
            tags_data = validated_data.pop("tags")
            tag_objs = [
                Tag.objects.get_or_create(name=tag["name"])[0] for tag in tags_data
            ]
            instance.tags.set(tag_objs)

        return instance
