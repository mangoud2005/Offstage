from django.urls import path
from . import views

urlpatterns = [

    path(
        "events/<str:code>/register/",
        views.register_for_event,
        name="event_register",
    ),

    path(
        "profile/create/",
        views.create_applicant_profile,
        name="create_applicant_profile",
    ),

    path(
    "",
    views.home,
    name="home",
    ),

]