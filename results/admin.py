
from django.contrib import admin

from .models import EventResult


@admin.register(EventResult)
class EventResultAdmin(admin.ModelAdmin):
    list_display = (
        "event",
        "participant",
        "rank",
        "score",
        "is_published",
    )

    list_filter = ("is_published", "event")
    search_fields = (
        "event__title",
        "participant__username",
    )
