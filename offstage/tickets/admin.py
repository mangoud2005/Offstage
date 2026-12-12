from django.contrib import admin

from .models import Ticket


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):

    list_display = (
        "ticket_number",
        "registration",
        "status",
        "checked_in",
        "created_at",
    )

    list_filter = (
        "status",
        "checked_in",
    )

    search_fields = (
        "ticket_number",
        "registration__applicant__full_name",
        "registration__applicant__email",
        "registration__event__title",
    )

    readonly_fields = (
        "ticket_number",
        "qr_token",
        "qr_image",
        "created_at",
    )

# Register your models here.
