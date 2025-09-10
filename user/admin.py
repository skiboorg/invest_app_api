from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User
from .forms import UserCreationForm, UserChangeForm


class UserAdmin(BaseUserAdmin):
    form = UserChangeForm
    add_form = UserCreationForm

    list_display = (
        "id",
        "fio",
        "phone",
        "email",
        "is_investor",
        "subscription_expire",
        "is_staff",
    )
    search_fields = ("id", "fio", "phone", "email")
    ordering = ("id",)

    fieldsets = (
        (None, {"fields": ("phone", "password")}),
        ("Персональная информация", {"fields": ("fio", "email", "avatar", "is_investor", "subscription_expire")}),
        ("Права", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("fio", "phone", "email", "password1", "password2"),
        }),
    )


admin.site.register(User, UserAdmin)
