
from django.db import IntegrityError, transaction
from django.db.models import Count
from django.shortcuts import get_object_or_404

from rest_framework import generics, status
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.permissions import IsOrganizer, IsParticipant
from events.models import Event
from .models import Registration
from .serializers import RegistrationSerializer


class RegisterForEventView(APIView):
    permission_classes = [IsParticipant]

    def post(self, request, event_id):
        try:
            with transaction.atomic():
                event = get_object_or_404(
                    Event.objects.select_for_update(),
                    pk=event_id
                )

                if event.status != Event.Status.PUBLISHED:
                    raise ValidationError(
                        "Registration is only available for published events."
                    )

                current_count = Registration.objects.filter(
                    event=event,
                    status=Registration.Status.REGISTERED
                ).count()

                if current_count >= event.capacity:
                    raise ValidationError(
                        "Event capacity has been reached."
                    )

                registration = Registration.objects.create(
                    participant=request.user,
                    event=event
                )

        except IntegrityError:
            raise ValidationError(
                "You are already registered for this event."
            )

        serializer = RegistrationSerializer(registration)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )


class MyRegistrationsView(generics.ListAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [IsParticipant]

    def get_queryset(self):
        return Registration.objects.filter(
            participant=self.request.user
        ).select_related("event")


class EventParticipantsView(generics.ListAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [IsOrganizer]

    def get_queryset(self):
        event = get_object_or_404(
            Event,
            pk=self.kwargs["event_id"]
        )

        if event.owner != self.request.user:
            raise PermissionDenied(
                "You can only view participants of your own events."
            )

        return Registration.objects.filter(
            event=event,
            status=Registration.Status.REGISTERED
        ).select_related("participant")
