# Offstage

Event operations platform for an events company: publish an event, take registration for the event itself through a custom form built per event, check each applicant against that event's eligibility rules, and issue a QR ticket as a PDF by email when they qualify.

Django 5.2, SQLite, server-rendered templates. The registration-to-ticket path is finished and works end to end; the back-office side (venues, suppliers, clients, staff, logistics, finance) is modelled in the database and reachable through the Django admin, but its own screens are still empty files.

## What it looks like

![The application form](docs/screenshots/1-application.jpeg)

_The application form. Its fields are not hardcoded: each event defines its own, and this is the form an applicant fills in._

![The crew members form](docs/screenshots/2-crew-members-form.jpeg)

_The same dynamic form, here collecting the crew member details an event asks for._

![The event page](docs/screenshots/3-event-page.jpeg)

_An event page: dates, venue, description and the entry point to registering._

![The Django admin](docs/screenshots/4-admin.jpeg)

_The Django admin, where events, their requirements, their form fields, applicants and tickets are managed._

![The ticket](docs/screenshots/5-ticket.jpeg)

_The ticket. Sequential number, QR code and the event's own branding, emailed to the applicant as a PDF._

![The event list](docs/screenshots/6-event-lists.jpeg)

_The event list: every event currently open for registration._

## The flow that works

1. **Sign up / log in.** Custom user model (`accounts`), username and password, session login, 30-day sessions.
2. **Applicant profile.** Name, email, phone, national ID, birth date, gender, address, university, faculty, academic year, CV upload. A user can only have one profile (`OneToOneField`), and the app sends them back to the event they were registering for after they create it.
3. **Event catalogue.** Public home page lists the events with status `Open`, plus an event list and an event detail page addressed by a generated code (`EV-2026-0001`).
4. **Per-event registration form.** Each event owns its own form fields (`EventFormField`): text, textarea, number, email, phone, date, file and select, with choices and ordering. The form class is built at runtime from those rows (`DynamicRegistrationForm`), and every answer is stored as its own `RegistrationAnswer` row, files included.
5. **Eligibility engine.** Each event owns requirements (`EventRequirement`) on university, academic year, participant type, gender and age, each with an operator (`=`, `!=`, `>`, `>=`, `<`, `<=`, `IN`). `validate_registration()` runs them against the applicant and writes the verdict plus the reasons onto the registration. One registration per applicant per event is enforced by a database constraint.
6. **Ticketing.** An eligible registration gets a `Ticket`: a sequential ticket number built from the event's `ticket_prefix` and the year (`CS26-000001`), a UUID QR token, a generated QR image, a status and a check-in flag. The ticket is rendered to a PDF from an HTML template with WeasyPrint and emailed to the applicant as an attachment.
7. **Admin.** Every model that exists is registered, so the whole operation is manageable from `/admin/`: events, requirements, form fields, applicants, registrations and answers, tickets, universities, venues, suppliers, clients.

### Event branding

Branding is per event, not global: an event carries its own cover image, its own logo, an optional ticket banner, and a `ticket_prefix` that the ticket numbers are built from. Two examples of the kind of asset an event can be given:

![Cairo Sound Festival logo](docs/screenshots/logo-cairo-sound-festival.jpeg)
![Nile Jazz Night logo](docs/screenshots/logo-nile-jazz-night.jpeg)

## Stack

| Layer      | Choice                                                                                                                   |
| ---------- | ------------------------------------------------------------------------------------------------------------------------ |
| Framework  | Django 5.2 (`requirements.txt` pins `Django==5.2.15`)                                                                    |
| Database   | SQLite                                                                                                                   |
| Templates  | Django templates, one `base.html` plus per-app templates                                                                 |
| Styling    | Hand-written CSS in `static/css` (base, components, pages), self-hosted Inter and display fonts                          |
| Ticket PDF | WeasyPrint from `tickets/templates/tickets/ticket_pdf.html`; a second, older ReportLab renderer sits in `tickets/pdf.py` |
| QR codes   | `qrcode`                                                                                                                 |
| Email      | Gmail SMTP through `django.core.mail`                                                                                    |
| Config     | `python-dotenv`, reading `offstage/.env`                                                                                 |

## Project layout

```
offstage/                    # Django project (run manage.py from here)
├── manage.py
├── offstage/                # settings, urls, wsgi, asgi
├── accounts/                # custom user, register, login, logout
├── applicants/              # Applicant, EventRegistration, RegistrationAnswer, public home, registration flow
├── events/                  # Event, EventRequirement, EventFormField(+Choice), list/detail views, validation service
├── tickets/                 # Ticket model, QR generation, PDF renderers, email service
├── universities/ venues/ suppliers/ clients/      # reference data
├── employees/ volunteers/ logistics/ attendance/  # operations models
├── finance/ reports/ tasks/ notifications/        # empty scaffolds
└── dashboard/                                     # empty scaffold
static/                      # css, fonts, images
templates/                   # base.html, public pages, per-app templates
docs/screenshots/            # the screenshots and logos above
```

`settings.py` points `TEMPLATES`, `STATICFILES_DIRS` and `MEDIA_ROOT` at the parent of the project directory, which is why `static/`, `templates/` and `media/` sit next to `offstage/` and not inside it. `media/` is not committed; it is created at runtime and holds uploads.

## Run it

Python 3.11 or newer.

```bash
git clone <repo>
cd Offstage

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r offstage/requirements.txt

cd offstage
```

Create `offstage/.env` (it is git-ignored, and it must stay that way):

```
SECRET_KEY=change-me-to-a-long-random-string
EMAIL_HOST_USER=you@gmail.com
EMAIL_HOST_PASSWORD=your-gmail-app-password
```

Then:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the public site and http://127.0.0.1:8000/admin/ for the back office. Create a venue, a client, a university and an event in the admin before registering anyone: an event needs a venue, a client and a ticket prefix, and a form field or two to be worth registering for.

**Ticket email while developing.** Issuing a ticket sends a real email through Gmail, and it happens inside the same transaction as the registration, so a rejected SMTP login rolls the whole registration back. To develop without a mailbox, add this to `settings.py` locally:

```python
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
```

## What is finished and what is not

| Area                                                            | State                                                                    |
| --------------------------------------------------------------- | ------------------------------------------------------------------------ |
| Accounts, login, registration                                   | Working                                                                  |
| Applicant profile with CV upload                                | Working                                                                  |
| Dynamic per-event registration form                             | Working                                                                  |
| Eligibility rules engine                                        | Working, with the gaps below                                             |
| Ticket number, QR, PDF, email                                   | Working                                                                  |
| Event list, event page, public home page                        | Working                                                                  |
| Admin for every model that exists                               | Working                                                                  |
| Venue, supplier, client, employee, volunteer, logistics screens | Models and admin only, views and templates are empty                     |
| Attendance check-in, reports, finance, tasks, notifications     | Empty scaffolds                                                          |
| Dashboard                                                       | No working page yet: the app is registered with no views and no template |

## Known gaps

- `validate_registration()` reads `applicant.participant_type`, which the `Applicant` model does not have, so a `Participant Type` requirement raises an error instead of validating. The applicant side models graduate status as an academic year instead.
- Two ticket PDF renderers exist: the WeasyPrint one used by email, and a ReportLab one in `tickets/pdf.py` that nothing calls.
- No tests beyond Django's default stubs.
- `DEBUG = True` and `ALLOWED_HOSTS = []`: development settings, not deployment settings.
- Ticket check-in has a field and a QR token but no view that reads it yet.
- `tickets/urls.py` has an empty `urlpatterns`, so there is no page to view or download a ticket outside the email.
