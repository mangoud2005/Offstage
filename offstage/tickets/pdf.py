from io import BytesIO

from reportlab.platypus import SimpleDocTemplate
from reportlab.lib.pagesizes import A4

from tickets.models import Ticket

from reportlab.platypus import Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_ticket_pdf(ticket: Ticket):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    elements = []
    
    elements.append(
        Paragraph(
            "<b><font size=20>OFFSTAGE</font></b>",
            styles["Title"]
        )
    )
    
    elements.append(
        Paragraph(
            f"<b>Ticket Number:</b> {ticket.ticket_number}",
            styles["Normal"]
        )
    )
    
    elements.append(
        Paragraph(
            f"<b>Applicant:</b> {ticket.registration.applicant.full_name}",
            styles["Normal"]
        )
    )
    
    elements.append(
        Paragraph(
            f"<b>Event:</b> {ticket.registration.event.title}",
            styles["Normal"]
        )
    )
    
    elements.append(
        Paragraph(
            f"<b>Date:</b> {ticket.registration.event.start_date}",
            styles["Normal"]
        )
    )

    pdf.build(elements)

    buffer.seek(0)

    return buffer