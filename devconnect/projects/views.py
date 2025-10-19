from rest_framework import generics, permissions
from .models import Project
from .serializers import ProjectSerializer
from django.db.models import Q
from .models import Tag
from .serializers import TagSerializer


class TagListView(generics.ListAPIView):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer


class ProjectListCreateView(generics.ListCreateAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            queryset = Project.objects.filter(Q(is_public=True) | Q(owner=user))
        else:
            queryset = Project.objects.filter(is_public=True)

        tag_name = self.request.query_params.get("tag")
        if tag_name:
            queryset = queryset.filter(tags__name=tag_name)
        return queryset

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)
