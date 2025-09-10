from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import (
    ProjectType,
    FundingFormat,
    FavoriteProject,
    ProjectTicket,
    ProjectFile,
    Project,
)
from .serializers import (
    ProjectTypeSerializer,
    FundingFormatSerializer,
    FavoriteProjectSerializer,
    ProjectTicketSerializer,
    ProjectFileSerializer,
    ProjectSerializer,
    ProjectCreateUpdateSerializer,
)


class ProjectTypeViewSet(viewsets.ModelViewSet):
    queryset = ProjectType.objects.all()
    serializer_class = ProjectTypeSerializer
    permission_classes = [permissions.AllowAny]


class FundingFormatViewSet(viewsets.ModelViewSet):
    queryset = FundingFormat.objects.all()
    serializer_class = FundingFormatSerializer
    permission_classes = [permissions.AllowAny]


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return ProjectCreateUpdateSerializer
        return ProjectSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def add_feedback(self, request, pk=None):
        print(request.data)
        user = request.user
        project = self.get_object()
        ProjectTicket.objects.create(
            user=user,
            project=project,
            text=request.data['message'],
        )
        return Response({'detail': 'Добавлено в избранное'})

    @action(detail=True, methods=['post'])
    def add_favorite(self, request, pk=None):
        user = request.user
        project = self.get_object()
        FavoriteProject.objects.get_or_create(user=user, project=project)
        return Response({'detail': 'Добавлено в избранное'})

    @action(detail=True, methods=['post'])
    def remove_favorite(self, request, pk=None):
        user = request.user
        project = self.get_object()
        FavoriteProject.objects.filter(user=user, project=project).delete()
        return Response({'detail': 'Удалено из избранного'})


class FavoriteProjectViewSet(viewsets.ModelViewSet):
    queryset = FavoriteProject.objects.all()
    serializer_class = FavoriteProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)



class ProjectTicketViewSet(viewsets.ModelViewSet):
    queryset = ProjectTicket.objects.all()
    serializer_class = ProjectTicketSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_queryset(self):
        user = self.request.user
        if user.is_investor:
            # инвестор видит свои тикеты
            return ProjectTicket.objects.filter(user=user)
        else:
            # не инвестор видит тикеты проектов, где он является владельцем
            return ProjectTicket.objects.filter(project__user=user)



class ProjectFileViewSet(viewsets.ModelViewSet):
    queryset = ProjectFile.objects.all()
    serializer_class = ProjectFileSerializer
    permission_classes = [permissions.IsAuthenticated]
