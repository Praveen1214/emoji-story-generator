from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import F
from .models import EmojiStory, TranslationHistroy
from .serializers import EmojiStorySerializer
from .translation_rules import translate_emoji_story


class EmojiStoryListCreateView(generics.ListCreateAPIView):
    queryset = EmojiStory.objects.all().order_by("-created_at")
    serializer_class = EmojiStorySerializer

    def create(self, request, *args, **kwargs):
        emoji_sequence = request.data.get("emoji_sequence", "").strip()
        author_nickname = request.data.get("author_nickname", "Anonymous").strip() or "Anonymous"

        if not emoji_sequence:
            return Response(
                {"error": "Emoji sequence is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Basic validation: restrict length
        if len(emoji_sequence) > 200:
            return Response(
                {"error": "Emoji story is too long"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        translation = translate_emoji_story(emoji_sequence, author_nickname)

        story = EmojiStory.objects.create(
            emoji_sequence=emoji_sequence,
            translation=translation,
            author_nickname=author_nickname,
        )

        TranslationHistroy.objects.create(
            story=story,
            translation=translation,
        )

        serializer = self.get_serializer(story)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class EmojiStoryDetailView(generics.RetrieveAPIView):
    queryset = EmojiStory.objects.all()
    serializer_class = EmojiStorySerializer
    lookup_field = "id"


class EmojiStoryLikeView(APIView):
    def post(self, request, id):
        try:
            story = EmojiStory.objects.get(id=id)
        except EmojiStory.DoesNotExist:
            return Response({"error": "Story not found"}, status=status.HTTP_404_NOT_FOUND)

        story.likes = F("likes") + 1
        story.save(update_fields=["likes"])
        story.refresh_from_db()

        return Response({"likes": story.likes})


class TranslatePreviewView(APIView):
    """
    For live preview without saving story
    """

    def post(self, request):
        emoji_sequence = request.data.get("emoji_sequence", "").strip()
        nickname = request.data.get("author_nickname") or "Someone"

        if not emoji_sequence:
            return Response(
                {"error": "Emoji sequence is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        translation = translate_emoji_story(emoji_sequence, nickname)
        return Response({"translation": translation})
