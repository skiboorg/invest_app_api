from rest_framework import serializers
from .models import (
    ProjectType,
    FundingFormat,
    FavoriteProject,
    ProjectTicket,
    ProjectFile,
    Project
)
from django.contrib.auth import get_user_model
User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['fio', 'avatar']

class ProjectTicketSerializer(serializers.ModelSerializer):
    project = serializers.SerializerMethodField()
    user = UserSerializer(read_only=True)
    class Meta:
        model = ProjectTicket
        fields = ['id', 'text', 'created_at', 'user','project']

    def get_project(self, obj):
        return {
            'name':obj.project.name,
            'cover':str(obj.project.cover.url),
        }

class ProjectTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectType
        fields = "__all__"


class FundingFormatSerializer(serializers.ModelSerializer):
    class Meta:
        model = FundingFormat
        fields = "__all__"


class ProjectFileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectFile
        fields = ["id", "name", "description", "file"]


class ProjectSerializer(serializers.ModelSerializer):
    project_types = ProjectTypeSerializer(many=True, read_only=True)
    funding_formats = FundingFormatSerializer(many=True, read_only=True)
    files = ProjectFileSerializer(many=True, read_only=True)
    tickets = serializers.SerializerMethodField()
    user = UserSerializer(read_only=True)
    class Meta:
        model = Project
        fields = [
            "id",
            "user",
            "name",
            "cover",
            "short_description",
            "required_amount",
            "required_amount_description",
            "deadline_description",
            "detailed_description",
            "project_types",
            "funding_formats",
            "legal_format",
            "presentation",
            "business_plan",
            "files",
            "tickets"
        ]

    def get_tickets(self, obj):
        user = self.context['request'].user
        if user.is_investor:
            # инвестор видит свои тикеты только
            tickets = obj.tickets.filter(user=user)
        else:
            # владелец проекта видит все тикеты к своему проекту
            tickets = obj.tickets.all()
        return ProjectTicketSerializer(tickets, many=True).data


class ProjectFileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectFile
        fields = ("id", "name", "description", "file")

class ProjectCreateUpdateSerializer(serializers.ModelSerializer):
    project_types = serializers.PrimaryKeyRelatedField(
        queryset=ProjectType.objects.all(),
        many=True,
        write_only=True
    )
    funding_formats = serializers.PrimaryKeyRelatedField(
        queryset=FundingFormat.objects.all(),
        many=True,
        write_only=True
    )
    files = serializers.ListField(
        child=serializers.DictField(), write_only=True, required=False
    )

    class Meta:
        model = Project
        fields = (
            "id", "name", "cover", "short_description",
            "required_amount", "required_amount_description",
            "deadline_description", "detailed_description",
            "legal_format", "presentation", "business_plan",
            "project_types", "funding_formats", "files"
        )

    def to_internal_value(self, data):
        data = data.copy()  # QueryDict immutable

        # Преобразуем project_types и funding_formats в списки int
        if "project_types" in data:
            data.setlist("project_types", [int(x) for x in data.getlist("project_types")])
        if "funding_formats" in data:
            data.setlist("funding_formats", [int(x) for x in data.getlist("funding_formats")])

        # Собираем files
        files = []
        for key in data.keys():
            if key.startswith("files["):
                # key: files[0][name]
                import re
                m = re.match(r"files\[(\d+)\]\[(\w+)\]", key)
                if m:
                    idx, field = m.groups()
                    while len(files) <= int(idx):
                        files.append({})
                    files[int(idx)][field] = data.getlist(key)[0] if field != "file" else data.getlist(key)[0]
        data.setlist("files", files)

        return super().to_internal_value(data)

    def create(self, validated_data):
        files_data = validated_data.pop("files", [])
        project_types = validated_data.pop("project_types", [])
        funding_formats = validated_data.pop("funding_formats", [])

        project = Project.objects.create(**validated_data)
        project.project_types.set(project_types)
        project.funding_formats.set(funding_formats)

        for file_data in files_data:
            if "file" in file_data:
                ProjectFile.objects.create(project=project, **file_data)


        return project

class FavoriteProjectSerializer(serializers.ModelSerializer):
    project = ProjectSerializer(read_only=True)
    class Meta:
        model = FavoriteProject
        fields = ["id", "project"]



