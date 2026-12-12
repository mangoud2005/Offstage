from django.shortcuts import render
from .models import Event
from django.shortcuts import get_object_or_404


def event_list(request):

    events = Event.objects.filter(
        status=Event.Status.OPEN
    ).order_by("start_date")

    return render(
        request,
        "events/list.html",
        {
            "events": events
        }
    )

def event_details(request, code):

    event = get_object_or_404(
        Event,
        code=code
    )

    return render(
        request,
        "events/details.html",
        {
            "event": event
        }
    )

# Create your views here.
