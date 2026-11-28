
from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.permissions import IsOrganizer
from .models import Event, Stage, EventAttribute, EventAttributeValue
from .serializers import (
    EventSerializer,
    StageSerializer,
    EventAttributeSerializer,
    EventAttributeValueSerializer,
)


class EventListCreateView(generics.ListCreateAPIView):
    serializer_class = EventSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsOrganizer()]
        return [AllowAny()]

    def get_queryset(self):
        queryset = Event.objects.filter(
            status=Event.Status.PUBLISHED
        )

        if self.request.user.is_authenticated:
            if self.request.user.role == "organizer":
                queryset = Event.objects.filter(
                    owner=self.request.user
                ) | queryset

        return queryset.distinct()

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class EventDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = EventSerializer

    def get_permissions(self):
        if self.request.method in ["PUT", "PATCH", "DELETE"]:
            return [IsOrganizer()]
        return [AllowAny()]

    def get_queryset(self):
        if self.request.method in ["PUT", "PATCH", "DELETE"]:
            return Event.objects.filter(owner=self.request.user)

        queryset = Event.objects.filter(
            status=Event.Status.PUBLISHED
        )

        if self.request.user.is_authenticated:
            if self.request.user.role == "organizer":
                queryset = Event.objects.filter(
                    owner=self.request.user
                ) | queryset

        return queryset.distinct()

    def perform_update(self, serializer):
        if "status" in self.request.data:
            raise ValidationError(
                "Use the status endpoint to change event status."
            )

        serializer.save()


class EventStatusUpdateView(APIView):
    permission_classes = [IsOrganizer]

    allowed_transitions = {
        Event.Status.DRAFT: Event.Status.PUBLISHED,
        Event.Status.PUBLISHED: Event.Status.CLOSED,
        Event.Status.CLOSED: Event.Status.FINISHED,
    }

    def patch(self, request, pk):
        event = get_object_or_404(Event, pk=pk)

        if event.owner != request.user:
            raise PermissionDenied(
                "You can only manage your own events."
            )

        new_status = request.data.get("status")
        expected_status = self.allowed_transitions.get(event.status)

        if new_status != expected_status:
            raise ValidationError(
                "Invalid status transition."
            )

        event.status = new_status
        event.save(update_fields=["status", "updated_at"])

        return Response(EventSerializer(event).data)


class StageListCreateView(generics.ListCreateAPIView):
    serializer_class = StageSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsOrganizer()]
        return [AllowAny()]

    def get_event(self):
        return get_object_or_404(Event, pk=self.kwargs["event_id"])

    def get_queryset(self):
        event = self.get_event()

        if (
            event.status != Event.Status.PUBLISHED
            and not (
                self.request.user.is_authenticated
                and self.request.user == event.owner
            )
        ):
            return Stage.objects.none()

        return Stage.objects.filter(event=event)

    def perform_create(self, serializer):
        event = self.get_event()

        if event.owner != self.request.user:
            raise PermissionDenied(
                "You can only manage stages of your own events."
            )

        serializer.save(event=event)


class StageDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = StageSerializer

    def get_permissions(self):
        if self.request.method in ["PUT", "PATCH", "DELETE"]:
            return [IsOrganizer()]
        return [AllowAny()]

    def get_queryset(self):
        queryset = Stage.objects.filter(
            event__status=Event.Status.PUBLISHED
        )

        if self.request.user.is_authenticated:
            if self.request.user.role == "organizer":
                queryset = Stage.objects.filter(
                    event__owner=self.request.user
                ) | queryset

        return queryset.distinct()

    def perform_update(self, serializer):
        if "event" in self.request.data:
            raise ValidationError(
                "A stage cannot be moved to another event."
            )

        if serializer.instance.event.owner != self.request.user:
            raise PermissionDenied(
                "You can only manage your own event stages."
            )

        serializer.save()

    def perform_destroy(self, instance):
        if instance.event.owner != self.request.user:
            raise PermissionDenied(
                "You can only manage your own event stages."
            )

        instance.delete()


class EventAttributeListCreateView(generics.ListCreateAPIView):
    queryset = EventAttribute.objects.all()
    serializer_class = EventAttributeSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsOrganizer()]
        return [AllowAny()]


class EventAttributeValueListCreateView(
    generics.ListCreateAPIView
):
    serializer_class = EventAttributeValueSerializer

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

        if (
            event.status != Event.Status.PUBLISHED
            and not (
                self.request.user.is_authenticated
                and self.request.user == event.owner
            )
        ):
            return EventAttributeValue.objects.none()

        return EventAttributeValue.objects.filter(event=event)

    def perform_create(self, serializer):
        event = self.get_event()

        if event.owner != self.request.user:
            raise PermissionDenied(
                "You can only manage attributes of your own events."
            )

        serializer.save(event=event)


class EventAttributeValueDetailView(
    generics.RetrieveUpdateDestroyAPIView
):
    serializer_class = EventAttributeValueSerializer
    permission_classes = [IsOrganizer]

    def get_queryset(self):
        return EventAttributeValue.objects.filter(
            event__owner=self.request.user
        )

    def perform_update(self, serializer):
        if "event" in self.request.data:
            raise ValidationError(
                "An attribute value cannot be moved to another event."
            )

        serializer.save()
