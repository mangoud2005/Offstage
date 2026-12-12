from django.db import transaction

from tickets.models import Ticket
from tickets.services.email import send_ticket_email


@transaction.atomic
def generate_ticket(registration):

    ticket, created = Ticket.objects.get_or_create(
        registration=registration
    )

    if created:
        send_ticket_email(ticket)

    return ticket