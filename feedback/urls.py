
from django.urls import path

from .views import CreateFeedbackView, MyFeedbackView


urlpatterns = [
    path("", CreateFeedbackView.as_view(), name="feedback-create"),
    path("my/", MyFeedbackView.as_view(), name="my-feedback"),
]
