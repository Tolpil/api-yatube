from rest_framework import viewsets

from posts.models import Group

from .serializers import GroupSerializer


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet для чтения групп.

    Создание и изменение групп доступно только через админку,
    поэтому используется ReadOnlyModelViewSet (POST возвращает 405).
    """

    queryset = Group.objects.all()
    serializer_class = GroupSerializer
