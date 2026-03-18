from django.db import models
from django.contrib.auth.models import User


class Post(models.Model):

    STATUS_CHOICES = [
        ('draft',     'Draft'),
        ('published', 'Published'),
    ]

    title   = models.CharField(max_length=200)
    body    = models.TextField()
    author  = models.ForeignKey(User, on_delete=models.CASCADE)
    status  = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    created = models.DateTimeField(auto_now_add=True)
    read_count = models.PositiveIntegerField(default=0)
    def __str__(self):
        return self.title


class Comment(models.Model):

    MOOD_CHOICES = [
        ('positive', 'Positive'),
        ('neutral',  'Neutral'),
        ('negative', 'Negative'),
    ]

    post    = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author  = models.ForeignKey(User, on_delete=models.CASCADE)
    body    = models.TextField()
    mood    = models.CharField(max_length=10, choices=MOOD_CHOICES, default='neutral')
    created = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'{self.author} on "{self.post}"'
    
