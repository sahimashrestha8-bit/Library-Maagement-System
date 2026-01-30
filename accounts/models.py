from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    USER_TYPES = (
        ('librarian', 'Librarian'),
        ('member', 'Member'),
    )

    user_type = models.CharField(
        max_length=20,
        choices=USER_TYPES,
        default='member'
    )

    def is_librarian(self):
        return self.user_type == 'librarian'
