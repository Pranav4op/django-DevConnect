from rest_framework import generics, permissions
from .models import BlogPost
from .serializers import BlogPostSerializer
from django.db.models import Q


# Create your views here.
class BlogPostListCreateView(generics.ListCreateAPIView):
    serializer_class = BlogPostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    def get_queryset(self):
        queryset = BlogPost.objects.filter(is_public=True)
        tag_name = self.request.query_params.get("tag")
        if tag_name:
            queryset = queryset.filter(tags__name__istartswith=tag_name)
        return queryset


class BlogPostDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BlogPostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            return BlogPost.objects.filter(Q(author=user) | Q(is_public=True))
        return BlogPost.objects.filter(is_public=True)
