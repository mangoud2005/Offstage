from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):

    fieldsets = UserAdmin.fieldsets + (
        (
            "OffStage Information",
            {
                "fields": (
                    "phone",
                    "profile_image",
                    "hire_date",
                )
            },
        ),
    )
# Register your models here.
