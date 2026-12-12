from django.contrib import admin
from .models import Logistics , LogisticsItem

class LogisticsItemInline(admin.TabularInline):
    model = LogisticsItem
    extra = 1


@admin.register(Logistics)
class LogisticsAdmin(admin.ModelAdmin):

    list_display = (
        "event",
        "supplier",
        "category",
        "created_at",
    )

    search_fields = (
        "event__title",
        "supplier__name",
    )

    list_filter = (
        "category",
        "event",
        "supplier",
    )

    inlines = [
        LogisticsItemInline,
    ]

@admin.register(LogisticsItem)
class LogisticsItemAdmin(admin.ModelAdmin):

    list_display = (
        "item_name",
        "logistics",
        "quantity",
        "unit",
        "unit_price",
        "total_price",
    )

    search_fields = (
        "item_name",
        "logistics__event__title",
        "logistics__supplier__name",
    )

    list_filter = (
        "unit",
        "logistics__category",
    )

    readonly_fields = (
        "total_price",
        "created_at",
        "updated_at",
    )
# Register your models here.
