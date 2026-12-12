from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.db import transaction
from events.models import Event, EventFormField
from tickets.services import generate_ticket
from .models import Applicant, EventRegistration,RegistrationAnswer
from .forms import DynamicRegistrationForm
from events.services.validation import validate_registration
from django.contrib.auth.decorators import login_required
from .forms import ApplicantForm
from events.models import Event


def home(request):

    featured_events = Event.objects.filter(
        status=Event.Status.OPEN
    ).order_by("start_date")[:3]

    return render(
        request,
        "public/home.html",
        {
            "featured_events": featured_events,
        },
    )


@login_required
def create_applicant_profile(request):

    if hasattr(request.user, "applicant_profile"):
        return redirect("event_list")

    if request.method == "POST":

        form = ApplicantForm(request.POST, request.FILES)

        if form.is_valid():

            applicant = form.save(commit=False)

            applicant.user = request.user

            applicant.save()

            event_code = request.session.pop(
                "pending_event",
                None
            )


            if event_code:
                return redirect(
                    "event_register",
                    code=event_code
                )

            return redirect("event_list")

    else:

        form = ApplicantForm()

    return render(
        request,
        "applicants/profile_form.html",
        {
            "form": form
        }
    )

@login_required
def register_for_event(request, code):

    with transaction.atomic():

        event = get_object_or_404(
            Event,
            code=code
        )

        if request.method == "POST":

            form = DynamicRegistrationForm(
                event,
                request.POST,
                request.FILES
            )

        else:

            form = DynamicRegistrationForm(event)

        try:
            applicant = request.user.applicant_profile

        except Applicant.DoesNotExist:

            request.session["pending_event"] = event.code

            return redirect("create_applicant_profile")

        if EventRegistration.objects.filter(
            applicant=applicant,
            event=event
        ).exists():

            messages.warning(
                request,
                "You have already registered for this event."
            )

            return render(
                request,
                "applicants/register.html",
                {
                    "event": event,
                    "form": form,
                }
            )

        if request.method == "POST" and form.is_valid():

            registration = EventRegistration.objects.create(
                applicant=applicant,
                event=event,
            )

            result = validate_registration(
                applicant,
                event
            )

            registration.is_eligible = result["eligible"]
            registration.validation_notes = "\n".join(result["errors"])

            registration.save()
            for field in event.form_fields.all():

                field_name = f"field_{field.id}"

                if field.field_type == EventFormField.FieldType.FILE:
                
                    RegistrationAnswer.objects.create(
                        registration=registration,
                        field=field,
                        uploaded_file=request.FILES.get(field_name)
                    )

                else:
                
                    RegistrationAnswer.objects.create(
                        registration=registration,
                        field=field,
                        answer=str(
                            form.cleaned_data.get(field_name, "")
                        )
                    )

            if result["eligible"]:

                generate_ticket(registration)

                messages.success(
                    request,
                    "Registration completed successfully."
                )

            else:

                messages.info(
                    request,
                    "Your registration has been received successfully."
                )

            return redirect(
                "event_details",
                code=event.code
            )

        return render(
            request,
            "applicants/register.html",
            {
                "event": event,
                "form": form,
            }
        )

