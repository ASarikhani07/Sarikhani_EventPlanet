
from rest_framework import serializers

from .models import (
    Event,
    Stage,
    EventAttribute,
    EventAttributeValue,
)


class EventSerializer(serializers.ModelSerializer):

    class Meta:
        model = Event
        fields = [
            "id",
            "title",
            "description",
            "start_datetime",
            "end_datetime",
            "capacity",
            "status",
            "owner",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "owner",
            "status",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):
        start = attrs.get(
            "start_datetime",
            getattr(self.instance, "start_datetime", None)
        )
        end = attrs.get(
            "end_datetime",
            getattr(self.instance, "end_datetime", None)
        )

        if start and end and end <= start:
            raise serializers.ValidationError(
                "End time must be after start time."
            )

        return attrs


class StageSerializer(serializers.ModelSerializer):

    class Meta:
        model = Stage
        fields = [
            "id",
            "event",
            "title",
            "description",
            "order",
            "start_datetime",
            "end_datetime",
        ]
        read_only_fields = ["event"]

    def validate(self, attrs):
        start = attrs.get(
            "start_datetime",
            getattr(self.instance, "start_datetime", None)
        )
        end = attrs.get(
            "end_datetime",
            getattr(self.instance, "end_datetime", None)
        )

        if start and end and end <= start:
            raise serializers.ValidationError(
                "End time must be after start time."
            )

        return attrs


class EventAttributeSerializer(serializers.ModelSerializer):

    class Meta:
        model = EventAttribute
        fields = [
            "id",
            "name",
            "data_type",
            "description",
        ]


class EventAttributeValueSerializer(serializers.ModelSerializer):

    class Meta:
        model = EventAttributeValue
        fields = [
            "id",
            "event",
            "attribute",
            "text_value",
            "integer_value",
            "decimal_value",
            "boolean_value",
            "date_value",
        ]
        read_only_fields = ["event"]

    def validate(self, attrs):
        attribute = attrs.get(
            "attribute",
            getattr(self.instance, "attribute", None)
        )

        values = {
            "text": attrs.get(
                "text_value",
                getattr(self.instance, "text_value", None)
            ),
            "integer": attrs.get(
                "integer_value",
                getattr(self.instance, "integer_value", None)
            ),
            "decimal": attrs.get(
                "decimal_value",
                getattr(self.instance, "decimal_value", None)
            ),
            "boolean": attrs.get(
                "boolean_value",
                getattr(self.instance, "boolean_value", None)
            ),
            "date": attrs.get(
                "date_value",
                getattr(self.instance, "date_value", None)
            ),
        }

        if attribute:
            for field, value in values.items():
                if field == attribute.data_type:
                    if value is None:
                        raise serializers.ValidationError(
                            f"{field}_value is required."
                        )
                elif value is not None:
                    raise serializers.ValidationError(
                        f"Only {attribute.data_type}_value is allowed."
                    )

        return attrs
