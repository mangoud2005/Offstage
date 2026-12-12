from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.event_list,
        name="event_list"
    ),

    path(
    "<str:code>/",
    views.event_details,
    name="event_details"
    ),

]