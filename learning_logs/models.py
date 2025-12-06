from django.db import models
from django.contrib.auth.models import User

class Topic(models.Model):
    """the topic to learn."""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        """please return a string rep of the model."""
        return self.text

class Entry(models.Model):
    """now what have we learned today?"""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        """please return a string rep of the model"""
        return f"{self.text[:50]}..."
