from django.contrib import admin
from .models import Applicant, EventRegistration


@admin.register(Applicant)
class ApplicantAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "user",
        "full_name",
        "email",
        "phone",
        "university",
        "academic_year",
        "created_at",
    )

    search_fields = (
        "user__username",
        "user__email",
        "full_name",
        "email",
        "phone",
    )

    list_filter = (
        "university",
        "academic_year",
        "gender",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    ordering = (
        "-id",
    )


@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "applicant",
        "user",
        "event",
        "is_eligible",
        "applied_at",
    )

    search_fields = (
        "applicant__full_name",
        "applicant__user__username",
        "event__title",
        "event__code",
    )

    list_filter = (
        "is_eligible",
        "event",
    )

    readonly_fields = (
        "applied_at",
        "updated_at",
    )

    ordering = (
        "-id",
    )

    @admin.display(description="User")
    def user(self, obj):
        return obj.applicant.user.username