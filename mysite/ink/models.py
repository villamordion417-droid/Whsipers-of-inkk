from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()

class Post(models.Model):
    CATEGORY_CHOICES = [
        ('love', 'Love'),
        ('pain', 'Pain'),
        ('hope', 'Hope'),
        ('youth', 'Youth'),
        ('life', 'Life'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    content = models.TextField()
    note = models.TextField(blank=True, null=True, help_text='Inspiration behind the writing (optional)')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} by {self.author.username}"
