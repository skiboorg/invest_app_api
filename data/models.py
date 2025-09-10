from django.db import models
from django.contrib.auth import get_user_model
from colorfield.fields import ColorField

User = get_user_model()


class ProjectType(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название")
    color = ColorField(default='#000000')

    def __str__(self):
        return self.name


class FundingFormat(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название")
    color = ColorField(default='#000000')

    def __str__(self):
        return self.name


class FavoriteProject(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="favorite_projects")
    project = models.ForeignKey("Project", on_delete=models.CASCADE, related_name="favorites")

    class Meta:
        unique_together = ("user", "project")
        verbose_name = "Избранный проект"
        verbose_name_plural = "Избранные проекты"

    def __str__(self):
        return f"{self.user} → {self.project}"


class ProjectTicket(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tickets")
    project = models.ForeignKey("Project", on_delete=models.CASCADE, related_name="tickets")
    created_at = models.DateTimeField(auto_now_add=True)
    text = models.TextField(verbose_name="Текст тикета")
    answer = models.TextField(blank=True, null=True, verbose_name="Ответ")
    is_new = models.BooleanField(default=True, verbose_name="Новый")
    is_answered = models.BooleanField(default=False, verbose_name="Отвечено")

    def __str__(self):
        return f"Тикет от {self.user} к {self.project}"


class ProjectFile(models.Model):
    project = models.ForeignKey("Project", on_delete=models.CASCADE, related_name="files")
    name = models.CharField(max_length=255, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    file = models.FileField(upload_to="projects/files/")

    def __str__(self):
        return f"{self.project} → {self.name}"


class Project(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="projects")
    name = models.CharField(max_length=255, verbose_name="Название")
    cover = models.ImageField(upload_to="projects/covers/", verbose_name="Обложка (640x320)")
    short_description = models.TextField(verbose_name="Короткое описание")
    required_amount = models.DecimalField(max_digits=15, decimal_places=2, verbose_name="Необходимая сумма")
    required_amount_description = models.CharField(max_length=255, verbose_name="Описание суммы")
    deadline_description = models.CharField(max_length=255, verbose_name="Сроки реализации")
    detailed_description = models.TextField(verbose_name="Подробное описание")
    project_types = models.ManyToManyField(ProjectType, related_name="projects", blank=True)
    funding_formats = models.ManyToManyField(FundingFormat, related_name="projects", blank=True)
    legal_format = models.TextField(verbose_name="Юридическое оформление")
    presentation = models.FileField(upload_to="projects/presentations/", blank=True, null=True)
    business_plan = models.FileField(upload_to="projects/business_plans/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return self.name
