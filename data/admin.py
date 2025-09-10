from django.contrib import admin
from .models import (
    ProjectType,
    FundingFormat,
    FavoriteProject,
    ProjectTicket,
    ProjectFile,
    Project,
)


class ProjectFileInline(admin.TabularInline):
    model = ProjectFile
    extra = 1


class ProjectTicketInline(admin.TabularInline):
    model = ProjectTicket
    extra = 1
    readonly_fields = ("created_at",)


class FavoriteProjectInline(admin.TabularInline):
    model = FavoriteProject
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "user", "required_amount", "deadline_description")
    search_fields = ("name", "user__phone", "user__fio")
    list_filter = ("project_types", "funding_formats",)
    inlines = [ProjectFileInline, ProjectTicketInline, FavoriteProjectInline]


@admin.register(ProjectType)
class ProjectTypeAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "color")
    search_fields = ("name",)


@admin.register(FundingFormat)
class FundingFormatAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "color")
    search_fields = ("name",)


@admin.register(ProjectFile)
class ProjectFileAdmin(admin.ModelAdmin):
    list_display = ("id", "project", "name", "description")
    search_fields = ("name", "project__name")


@admin.register(ProjectTicket)
class ProjectTicketAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "project", "is_new", "is_answered", "created_at")
    list_filter = ("is_new", "is_answered")
    search_fields = ("user__fio", "user__phone", "project__name")


@admin.register(FavoriteProject)
class FavoriteProjectAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "project")
    search_fields = ("user__fio", "user__phone", "project__name")
