
from rest_framework import serializers

from .models import EventResult


class EventResultSerializer(serializers.ModelSerializer):

    class Meta:
        model = EventResult
        fields = [
            "id",
            "event",
            "participant",
            "rank",
            "score",
            "is_published",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "event",
            "is_published",
            "created_at",
        ]

    def validate(self, attrs):
        rank = attrs.get(
            "rank",
            getattr(self.instance, "rank", None)
        )

        if rank is not None and rank < 1:
            raise serializers.ValidationError(
                "Rank must be at least 1."
            )

        return attrs
