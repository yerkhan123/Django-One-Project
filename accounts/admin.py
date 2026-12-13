from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.safestring import mark_safe

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("get_image", "username", "email", "gender", "is_staff", "is_active")
    list_filter = ("is_staff", "is_superuser", "is_active", "gender")
    search_fields = ("username", "email", "number")
    ordering = ("username",)

    fieldsets = (
        (None, {"fields": ("username", "password")}),
        ("Личная информация", {
            "fields": ("email", "image", "bio", "gender", "number"),
        }),
        ("Права доступа", {
            "fields": (
                "is_active",
                "is_staff",
                "is_superuser",
                "groups",
                "user_permissions",
            ),
        }),
        ("Важные даты", {"fields": ("last_login",)}),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "username",
                "email",
                "password1",
                "password2",
                "image",
                "bio",
                "gender",
                "number",
            ),
        }),
    )

    def get_image(self, obj):
        if not obj.image:
            return mark_safe("<b>Нет фото</b>")
        return mark_safe(f"<img src='{obj.image.url}' width='100px' height='100px'>")