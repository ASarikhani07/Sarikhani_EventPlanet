
from django.urls import path

from .views import (
    EventListCreateView,
    EventDetailView,
    EventStatusUpdateView,
    StageListCreateView,
    StageDetailView,
    EventAttributeListCreateView,
    EventAttributeValueListCreateView,
    EventAttributeValueDetailView,
)


urlpatterns = [
    path("", EventListCreateView.as_view(), name="event-list-create"),
    path("<int:pk>/", EventDetailView.as_view(), name="event-detail"),
    path(
        "<int:pk>/status/",
        EventStatusUpdateView.as_view(),
        name="event-status"
    ),

    path(
        "<int:event_id>/stages/",
        StageListCreateView.as_view(),
        name="stage-list-create"
    ),
    path(
        "stages/<int:pk>/",
        StageDetailView.as_view(),
        name="stage-detail"
    ),

    path(
        "attributes/",
        EventAttributeListCreateView.as_view(),
        name="attribute-list-create"
    ),
    path(
        "<int:event_id>/attributes/",
        EventAttributeValueListCreateView.as_view(),
        name="attribute-value-list-create"
    ),
    path(
        "attribute-values/<int:pk>/",
        EventAttributeValueDetailView.as_view(),
        name="attribute-value-detail"
    ),
]
