from django.db import models
from applicants.models import EventRegistration
import uuid
import qrcode
from io import BytesIO
from django.core.files import File
from django.conf import settings


class Ticket(models.Model):

    class Status(models.TextChoices):
        ACTIVE = "Active", "Active"
        CANCELLED = "Cancelled", "Cancelled"

    registration = models.OneToOneField(
        EventRegistration,
        on_delete=models.CASCADE,
        related_name="ticket"
    )

    ticket_number = models.CharField(
        max_length=30,
        unique=True,
        editable=False
    )

    qr_token = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

    qr_image = models.ImageField(
        upload_to="tickets/",
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE
    )

    checked_in = models.BooleanField(
        default=False
    )

    checked_in_at = models.DateTimeField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def generate_qr(self):

        qr = qrcode.make(
            f"{settings.SITE_URL}/tickets/checkin/{self.qr_token}/"
        )

        buffer = BytesIO()

        qr.save(buffer, format="PNG")

        filename = f"{self.ticket_number}.png"

        self.qr_image.save(
            filename,
            File(buffer),
            save=False
        )

    def save(self, *args, **kwargs):

        if not self.ticket_number:

            prefix = self.registration.event.ticket_prefix.upper()

            year = self.registration.event.start_date.year % 100

            last_ticket = Ticket.objects.filter(
                registration__event=self.registration.event
            ).order_by("-id").first()

            if last_ticket:
                number = int(last_ticket.ticket_number.split("-")[-1]) + 1
            else:
                number = 1

            self.ticket_number = f"{prefix}{year}-{number:06d}"

        super().save(*args, **kwargs)

        if not self.qr_image:
            self.generate_qr()
            super().save(update_fields=["qr_image"])

    def __str__(self):
        return self.ticket_number