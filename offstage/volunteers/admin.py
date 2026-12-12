from django.contrib import admin

from .models import Volunteer, VolunteerApplication

@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "email",
        "phone",
        "university",
        "faculty",
    )

    search_fields = (
        "full_name",
        "email",
        "phone",
        "university",
    )

    list_filter = (
        "academic_year",
        "university",
    )


@admin.register(VolunteerApplication)
class VolunteerApplicationAdmin(admin.ModelAdmin):

    list_display = (
        "volunteer",
        "event",
        "status",
        "assigned_role",
        "interview_date",
    )

    list_filter = (
        "status",
        "assigned_role",
        "event",
    )

    search_fields = (
        "volunteer__full_name",
        "event__title",
    )

    readonly_fields = (
        "applied_at",
        "updated_at",
    )

# Register your models here.
