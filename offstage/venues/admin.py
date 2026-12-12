from django.contrib import admin
from .models import Venue


@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "contact_person",
        "phone",
        "capacity",
        "created_at",
    )

    search_fields = (
        "name",
        "contact_person",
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
