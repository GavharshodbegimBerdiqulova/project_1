from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):

    list_display = (
        "username",
        "first_name",
        "last_name",
        "email",
        "phone_number",
        "is_staff",
        "is_active",
        "date_joined",
    )

    list_filter = (
        "is_staff",
        "is_active",
        "is_superuser",
        "groups",
        "date_joined",
    )

    search_fields = (
        "username",
        "first_name",
        "last_name",
        "email",
        "phone_number",
    )

    ordering = (
        "-date_joined",
    )

    list_per_page = 20

    fieldsets = (
        ("Asosiy ma'lumotlar", {
            "fields": (
                "username",
                "password",
            )
        }),

        ("Shaxsiy ma'lumotlar", {
            "fields": (
                "first_name",
                "last_name",
                "email",
                "phone_number",
            )
        }),

        ("Huquqlar", {
            "fields": (
                "is_active",
                "is_staff",
                "is_superuser",
                "groups",
                "user_permissions",
            )
        }),

        ("Muhim sanalar", {
            "fields": (
                "last_login",
                "date_joined",
            )
        }),
    )

    add_fieldsets = (
        ("User yaratish", {
            "classes": (
                "wide",
            ),
            "fields": (
                "username",
                "password1",
                "password2",
                "first_name",
                "last_name",
                "email",
                "phone_number",
                "is_staff",
                "is_active",
            ),
        }),
    )