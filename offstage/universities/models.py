from django.db import models


class University(models.Model):

    name = models.CharField(
        max_length=200,
        unique=True
    )

    short_name = models.CharField(
        max_length=20,
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["name"]
        verbose_name = "University"
        verbose_name_plural = "Universities"

    def __str__(self):
        return self.name

# Create your models here.
