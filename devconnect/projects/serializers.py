from rest_framework import serializers
from .models import Project, Tag
from profiles.serializers import OwnerSerializer


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["name"]
        extra_kwargs = {"name": {"validators": []}}


class ProjectSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True)
    owner = OwnerSerializer(read_only=True)

    class Meta:
        model = Project
        fields = "__all__"
        read_only_fields = ["owner", "created_at"]

    def validate_title(self, value):
        if len(value) < 5:
            raise serializers.ValidationError(
                "Title must be at least 5 characters long."
            )
        return value

    def create(self, validated_data):
        tags_data = validated_data.pop("tags", [])
        project = Project.objects.create(**validated_data)
        for tag in tags_data:
            tag_obj, _ = Tag.objects.get_or_create(name=tag["name"])
            project.tags.add(tag_obj)
        return project

    def update(self, instance, validated_data):
        raw_tags = validated_data.pop("tags", [])
        tags_data = [tag for tag in raw_tags if tag.get("name")]

        for attr, value in validated_data.items():
            if attr != "tags":
                setattr(instance, attr, value)
        instance.save()

        if tags_data:
            instance.tags.clear()
            for tag in tags_data:
                tag_obj, _ = Tag.objects.get_or_create(name=tag["name"])
                instance.tags.add(tag_obj)

        return instance
