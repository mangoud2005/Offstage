from django.db import models


class Supplier(models.Model):

    class Category(models.TextChoices):
        SOUND = "Sound", "Sound System"
        LIGHTING = "Lighting", "Lighting"
        STAGE = "Stage", "Stage"
        PRINTING = "Printing", "Printing"
        CATERING = "Catering", "Catering"
        PHOTOGRAPHY = "Photography", "Photography"
        TRANSPORTATION = "Transportation", "Transportation"
        SECURITY = "Security", "Security"
        DECORATION = "Decoration", "Decoration"
        OTHER = "Other", "Other"

    name = models.CharField(max_length=200)

    category = models.CharField(
        max_length=30,
        choices=Category.choices
    )

    contact_person = models.CharField(
        max_length=100,
        blank=True
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )

    email = models.EmailField(
        blank=True
    )

    address = models.TextField(
        blank=True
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
        ordering = ["name"]
        verbose_name = "Supplier"
        verbose_name_plural = "Suppliers"

    def __str__(self):
        return self.name

# Create your models here.
