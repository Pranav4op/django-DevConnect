from django.urls import path
from .views import ProjectListCreateView, ProjectDetailView
from .views import TagListView

urlpatterns = [
    path("", ProjectListCreateView.as_view(), name="project-list-create"),
    path("<int:pk>/", ProjectDetailView.as_view(), name="project-detail"),
    path("tags/", TagListView.as_view(), name="tag-list"),
]
