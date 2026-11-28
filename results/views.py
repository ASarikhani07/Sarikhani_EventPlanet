
from django.shortcuts import get_object_or_404

from rest_framework import generics
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from accounts.permissions import IsOrganizer
from events.models import Event

from .models import EventResult
from .serializers import EventResultSerializer


class EventResultListCreateView(generics.ListCreateAPIView):
    serializer_class = EventResultSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsOrganizer()]

        return [AllowAny()]

    def get_event(self):
        return get_object_or_404(
            Event,
            pk=self.kwargs["event_id"]
        )

    def get_queryset(self):
        event = self.get_event()

        if event.status == Event.Status.FINISHED:
            return EventResult.objects.filter(
                event=event,
                is_published=True
            )

        if (
            self.request.user.is_authenticated
            and self.request.user == event.owner
        ):
            return EventResult.objects.filter(event=event)

        return EventResult.objects.none()

    def perform_create(self, serializer):
        event = self.get_event()

        if event.owner != self.request.user:
            raise PermissionDenied(
                "You can only manage results of your own events."
            )

        if event.status != Event.Status.FINISHED:
            raise ValidationError(
                "Results can only be added after the event is finished."
            )

        serializer.save(event=event)


class PublishEventResultsView(generics.GenericAPIView):
    permission_classes = [IsOrganizer]

    def post(self, request, event_id):
        event = get_object_or_404(
            Event,
            pk=event_id
        )

        if event.owner != request.user:
            raise PermissionDenied(
                "You can only publish results of your own events."
            )

        if event.status != Event.Status.FINISHED:
            raise ValidationError(
                "Results can only be published after the event is finished."
            )

        results = EventResult.objects.filter(event=event)

        if not results.exists():
            raise ValidationError(
                "There are no results to publish."
            )

        results.update(is_published=True)

        return Response(
            {"message": "Event results published successfully."}
        )
