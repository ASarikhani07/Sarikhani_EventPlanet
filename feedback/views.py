
from rest_framework import generics
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated

from accounts.permissions import IsParticipant
from events.models import Event
from registrations.models import Registration

from .models import Feedback
from .serializers import FeedbackSerializer


class CreateFeedbackView(generics.CreateAPIView):
    serializer_class = FeedbackSerializer
    permission_classes = [IsParticipant]

    def perform_create(self, serializer):
        event_id = self.request.data.get("event")

        try:
            event = Event.objects.get(pk=event_id)
        except Event.DoesNotExist:
            raise ValidationError("Event does not exist.")

        if event.status != Event.Status.FINISHED:
            raise ValidationError(
                "Feedback can only be submitted after the event is finished."
            )

        is_registered = Registration.objects.filter(
            participant=self.request.user,
            event=event,
            status=Registration.Status.REGISTERED
        ).exists()

        if not is_registered:
            raise ValidationError(
                "You must be registered for this event to submit feedback."
            )

        if Feedback.objects.filter(
            participant=self.request.user,
            event=event
        ).exists():
            raise ValidationError(
                "You have already submitted feedback for this event."
            )

        serializer.save(
            participant=self.request.user,
            event=event
        )


class MyFeedbackView(generics.ListAPIView):
    serializer_class = FeedbackSerializer
    permission_classes = [IsParticipant]

    def get_queryset(self):
        return Feedback.objects.filter(
            participant=self.request.user
        ).select_related("event")
