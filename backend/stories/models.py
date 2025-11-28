import uuid
from django.db import models

class EmojiStory(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    emoji_sequence = models.TextField()
    translation = models.TextField()
    author_nickname = models.CharField(max_length=100)
    likes= models.PositiveBigIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author_nickname} : {self.emoji_sequence[:10]}..."
    
class TranslationHistroy(models.Model):
    story = models.ForeignKey(EmojiStory, on_delete=models.CASCADE, related_name='translation_histories')
    translation = models.TextField()
    votes = models.PositiveBigIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)