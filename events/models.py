
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class Event(models.Model):

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        PUBLISHED = "published", "Published"
        CLOSED = "closed", "Closed"
        FINISHED = "finished", "Finished"

    title = models.CharField(max_length=200)
    description = models.TextField()
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    capacity = models.PositiveIntegerField()
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="events"
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.end_datetime <= self.start_datetime:
            raise ValidationError(
                "Event end time must be after start time."
            )

        if self.capacity < 1:
            raise ValidationError(
                "Event capacity must be at least 1."
            )

    def __str__(self):
        return self.title


class Stage(models.Model):

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="stages"
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField()
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()

    class Meta:
        ordering = ["order"]
        constraints = [
            models.UniqueConstraint(
                fields=["event", "order"],
                name="unique_stage_order_per_event"
            )
        ]

    def clean(self):
        if self.end_datetime <= self.start_datetime:
            raise ValidationError(
                "Stage end time must be after start time."
            )

    def __str__(self):
        return f"{self.event.title} - {self.title}"


class EventAttribute(models.Model):

    class DataType(models.TextChoices):
        TEXT = "text", "Text"
        INTEGER = "integer", "Integer"
        DECIMAL = "decimal", "Decimal"
        BOOLEAN = "boolean", "Boolean"
        DATE = "date", "Date"

    name = models.CharField(max_length=100, unique=True)
    data_type = models.CharField(
        max_length=20,
        choices=DataType.choices
    )
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class EventAttributeValue(models.Model):

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="attribute_values"
    )
    attribute = models.ForeignKey(
        EventAttribute,
        on_delete=models.CASCADE,
        related_name="values"
    )

    text_value = models.TextField(null=True, blank=True)
    integer_value = models.IntegerField(null=True, blank=True)
    decimal_value = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )
    boolean_value = models.BooleanField(null=True, blank=True)
    date_value = models.DateField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["event", "attribute"],
                name="unique_event_attribute_value"
            )
        ]

    def clean(self):
        value_fields = {
            "text": self.text_value,
            "integer": self.integer_value,
            "decimal": self.decimal_value,
            "boolean": self.boolean_value,
            "date": self.date_value,
        }

        selected_field = self.attribute.data_type

        for field_name, value in value_fields.items():
            if field_name == selected_field:
                if value is None:
                    raise ValidationError(
                        f"A value for {selected_field} is required."
                    )
            elif value is not None:
                raise ValidationError(
                    f"Only {selected_field} value is allowed."
                )

    def __str__(self):
        return f"{self.event.title} - {self.attribute.name}"
