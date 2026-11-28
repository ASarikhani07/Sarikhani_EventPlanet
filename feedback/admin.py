
from django.contrib import admin

from .models import Feedback


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = (
        "participant",
        "event",
        "rating",
        "created_at",
    )

    list_filter = ("rating", "event")
    search_fields = (
        "participant__username",
        "event__title",
    )
