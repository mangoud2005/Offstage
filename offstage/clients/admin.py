from django.contrib import admin
from .models import Client


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "agent",
        "phone",
        "email",
        "created_at",
    )

    search_fields = (
        "name",
        "agent",
        "phone",
        "email",
    )

    list_filter = (
        "created_at",
    )

    ordering = (
        "name",
    )

# Register your models here.
