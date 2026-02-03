from django.db import models

class Tweet(models.Model):
    nickname = models.TextField(max_length=280)
    message = models.TextField(max_length=280)

    def __str__(self):
        return f"{self.nickname}: {self.message}"  # Return first 50 characters of the tweet
