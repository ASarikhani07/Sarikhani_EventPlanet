
from django.urls import path

from .views import (
    EventResultListCreateView,
    PublishEventResultsView,
)


urlpatterns = [
    path(
        "events/<int:event_id>/",
        EventResultListCreateView.as_view(),
        name="event-results"
    ),
    path(
        "events/<int:event_id>/publish/",
        PublishEventResultsView.as_view(),
        name="publish-event-results"
    ),
]
