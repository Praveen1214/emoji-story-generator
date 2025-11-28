from django.urls import path
from .views import (
    EmojiStoryListCreateView,
    EmojiStoryDetailView,
    EmojiStoryLikeView,
    TranslatePreviewView,
)

urlpatterns = [
    path("stories/", EmojiStoryListCreateView.as_view(), name="story-list-create"),
    path("stories/<uuid:id>/", EmojiStoryDetailView.as_view(), name="story-detail"),
    path("stories/<uuid:id>/like/", EmojiStoryLikeView.as_view(), name="story-like"),
    path("translate-preview/", TranslatePreviewView.as_view(), name="translate-preview"),
]
