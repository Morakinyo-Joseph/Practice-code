from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):
    title = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    author = models.CharField(
        max_length=100,
        null=True,
        blank=True 
    )
    year = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    active = models.BooleanField(
        default=True,
        null=True,
        blank=True
    )
    borrowed = models.BooleanField(
        default=False
    )
    borrowed_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.id} - {self.title}"
