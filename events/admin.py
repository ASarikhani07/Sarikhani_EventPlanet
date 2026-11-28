
from django.contrib import admin

from .models import (
    Event,
    Stage,
    EventAttribute,
    EventAttributeValue,
)


admin.site.register(Event)
admin.site.register(Stage)
admin.site.register(EventAttribute)
admin.site.register(EventAttributeValue)
