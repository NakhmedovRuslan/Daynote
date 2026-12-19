from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser

    list_display = [
        "email",
        "first_name",
        "last_name",
        "birth_date",
        "last_login",
        "email_verified",
    ]
    list_filter = ["email"]
    search_fields = ["email", "first_name", "last_name"]
    ordering = ["email"]

    readonly_fields = ("date_register", "date_joined", "last_login")

    fieldsets = (
        (None, {"fields": ("email", "password")}),
        (
            "Личная информация",
            {"fields": ("first_name", "last_name", "birth_date", "avatar")},
        ),
        (
            "Права доступа",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
        (
            "Дополнительно",
            {
                "fields": (
                    "email_verified",
                    "date_joined",
                    "last_login",
                )
            },
        ),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "first_name",
                    "last_name",
                    "birth_date",
                    "password1",
                    "password2",
                ),
            },
        ),
    )
