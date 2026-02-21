from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """
    Custom User model for Task Manager.
    """
    bio = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.username
