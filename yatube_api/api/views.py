from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied

from posts.models import Group, Post

from .constants import (
    PERMISSION_DENIED_DELETE,
    PERMISSION_DENIED_UPDATE,
)
from .serializers import (
    CommentSerializer,
    GroupSerializer,
    PostSerializer,
)


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet для чтения групп.

    Создание и изменение групп доступно только через админку,
    поэтому используется ReadOnlyModelViewSet (POST возвращает 405).
    """

    queryset = Group.objects.all()
    serializer_class = GroupSerializer


class PostViewSet(viewsets.ModelViewSet):
    """ViewSet для CRUD-операций с постами."""

    queryset = Post.objects.all()
    serializer_class = PostSerializer

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    def perform_update(self, serializer):
        if serializer.instance.author != self.request.user:
            raise PermissionDenied(PERMISSION_DENIED_UPDATE)
        serializer.save()

    def perform_destroy(self, instance):
        if instance.author != self.request.user:
            raise PermissionDenied(PERMISSION_DENIED_DELETE)
        instance.delete()


class CommentViewSet(viewsets.ModelViewSet):
    """ViewSet для CRUD-операций с комментариями к посту."""

    serializer_class = CommentSerializer

    def get_queryset(self):
        post = get_object_or_404(Post, pk=self.kwargs.get('post_id'))
        return post.comments.all()

    def perform_create(self, serializer):
        post = get_object_or_404(Post, pk=self.kwargs.get('post_id'))
        serializer.save(author=self.request.user, post=post)

    def perform_update(self, serializer):
        if serializer.instance.author != self.request.user:
            raise PermissionDenied(PERMISSION_DENIED_UPDATE)
        serializer.save()

    def perform_destroy(self, instance):
        if instance.author != self.request.user:
            raise PermissionDenied(PERMISSION_DENIED_DELETE)
        instance.delete()
