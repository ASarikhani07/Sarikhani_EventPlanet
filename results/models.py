
from django.db import models


class EventResult(models.Model):

    event = models.ForeignKey(
        "events.Event",
        on_delete=models.CASCADE,
        related_name="results"
    )
    participant = models.ForeignKey(
        "accounts.User",
        on_delete=models.CASCADE,
        related_name="event_results"
    )
    rank = models.PositiveIntegerField()
    score = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["rank"]
        constraints = [
            models.UniqueConstraint(
                fields=["event", "participant"],
                name="unique_event_participant_result"
            ),
            models.UniqueConstraint(
                fields=["event", "rank"],
                name="unique_event_result_rank"
            ),
        ]

    def __str__(self):
        return f"{self.event.title} - {self.participant.username}"
