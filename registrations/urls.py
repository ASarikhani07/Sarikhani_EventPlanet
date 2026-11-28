
from django.urls import path

from .views import (
    RegisterForEventView,
    MyRegistrationsView,
    EventParticipantsView,
)


urlpatterns = [
    path(
        "events/<int:event_id>/register/",
        RegisterForEventView.as_view(),
        name="event-register"
    ),
    path(
        "my/",
        MyRegistrationsView.as_view(),
        name="my-registrations"
    ),
    path(
        "events/<int:event_id>/participants/",
        EventParticipantsView.as_view(),
        name="event-participants"
    ),
]
