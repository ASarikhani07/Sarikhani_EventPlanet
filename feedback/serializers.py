from rest_framework import serializers

from .models import Feedback


class FeedbackSerializer(serializers.ModelSerializer):

    class Meta:
        model = Feedback
        fields = [
            "id",
            "participant",
            "event",
            "rating",
            "comment",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "participant",
            "event",
            "created_at",
        ]

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError(
                "Rating must be between 1 and 5."
            )

        return value