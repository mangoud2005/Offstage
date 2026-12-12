from django.contrib import admin
from .models import Event, EventRequirement ,EventFormField , EventFormFieldChoice

class EventRequirementInline(admin.TabularInline):
    model = EventRequirement
    extra = 1


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):

    list_display = (
        "code",
        "title",
        "client",
        "venue",
        "status",
        "start_date",
        "needed_workers",
    )

    search_fields = (
        "code",
        "title",
        "client__name",
        "venue__name",
    )

    list_filter = (
        "status",
        "start_date",
        "client",
        "venue",
    )

    ordering = (
        "-start_date",
    )

    filter_horizontal = (
        "suppliers",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    

    inlines = [
        EventRequirementInline,
    ]

class EventFormFieldChoiceInline(admin.TabularInline):
    model = EventFormFieldChoice
    extra = 1


@admin.register(EventFormField)
class EventFormFieldAdmin(admin.ModelAdmin):

    list_display = (
        "label",
        "event",
        "field_type",
        "required",
        "order",
    )

    list_filter = (
        "event",
        "field_type",
    )

    inlines = [
        EventFormFieldChoiceInline,
    ]