
from rest_framework import serializers

from .models import Registration


class RegistrationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Registration
        fields = [
            "id",
            "participant",
            "event",
            "status",
            "registered_at",
        ]
        read_only_fields = [
            "id",
            "participant",
            "status",
            "registered_at",
        ]
