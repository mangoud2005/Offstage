from io import BytesIO

from django.conf import settings
from django.core.mail import EmailMessage
from django.template.loader import render_to_string




def send_ticket_email(ticket):

    from weasyprint import HTML

    registration = ticket.registration
    applicant = registration.applicant
    event = registration.event

    html = render_to_string(
        "tickets/ticket_pdf.html",
        {
            "ticket": ticket,
            "registration": registration,
            "applicant": applicant,
            "event": event,
        },
    )

    pdf = BytesIO()

    HTML(string=html).write_pdf(pdf)

    pdf.seek(0)

    email = EmailMessage(
        subject=f"Your Ticket - {event.title}",
        body=(
            f"Hello {applicant.full_name},\n\n"
            "Your registration has been approved.\n"
            "Your ticket is attached as a PDF.\n\n"
            "See you at the event!"
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[applicant.email],
    )

    email.attach(
        f"{ticket.ticket_number}.pdf",
        pdf.read(),
        "application/pdf",
    )

    email.send()