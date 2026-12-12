from django.db import models

from events.models import Event
from suppliers.models import Supplier


class Logistics(models.Model):

    class Category(models.TextChoices):
        SOUND = "Sound", "Sound System"
        PRINTING = "Printing", "Printing"
        CATERING = "Catering", "Catering"
        STAGE = "Stage", "Stage"
        LIGHTING = "Lighting", "Lighting"
        TRANSPORTATION = "Transportation", "Transportation"
        SECURITY = "Security", "Security"
        DECORATION = "Decoration", "Decoration"
        OTHER = "Other", "Other"

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="logistics"
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE,
        related_name="logistics"
    )

    category = models.CharField(
        max_length=30,
        choices=Category.choices
    )

    notes = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["event", "supplier"]
        verbose_name = "Logistics"
        verbose_name_plural = "Logistics"
    
        constraints = [
            models.UniqueConstraint(
                fields=["event", "supplier", "category"],
                name="unique_supplier_category_per_event",
            )
        ]

    
    def __str__(self):
        return f"{self.event.code} - {self.supplier.name}"
    
class LogisticsItem(models.Model):

    class Unit(models.TextChoices):
        PIECE = "Piece", "Piece"
        BOTTLE = "Bottle", "Bottle"
        BOX = "Box", "Box"
        METER = "Meter", "Meter"
        DAY = "Day", "Day"
        HOUR = "Hour", "Hour"
        TRIP = "Trip", "Trip"
        PERSON = "Person", "Person"
        SET = "Set", "Set"
        OTHER = "Other", "Other"

    logistics = models.ForeignKey(
        Logistics,
        on_delete=models.CASCADE,
        related_name="items"
    )

    item_name = models.CharField(
        max_length=200
    )

    quantity = models.PositiveIntegerField()

    unit = models.CharField(
        max_length=20,
        choices=Unit.choices
    )

    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    total_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        editable=False
    )

    notes = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["item_name"]

    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)

    def __str__(self):
        return self.item_name

# Create your models here.
