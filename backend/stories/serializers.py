from rest_framework import serializers
from .models import EmojiStory, TranslationHistroy

class EmojiStorySerializer(serializers.ModelSerializer):
    class Meta:
        model = EmojiStory
        fields = [
            "id",
            "emoji_sequence",
            "translation",
            "author_nickname",
            "likes",
            "created_at",
        ]

class TranslationHistroySerializer(serializers.ModelSerializer):
    class Meta:
        model = TranslationHistroy
        fields = [
            "id",
            "story",
            "translation",
            "votes",
            "created_at",
        ]