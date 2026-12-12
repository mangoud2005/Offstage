from django.contrib import admin
from .models import Supplier


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "category",
        "contact_person",
        "phone",
        "created_at",
    )

    search_fields = (
        "name",
        "contact_person",
        "phone",
        "email",
    )

    list_filter = (
        "category",
        "created_at",
    )

    ordering = (
        "name",
    )

# Register your models here.
