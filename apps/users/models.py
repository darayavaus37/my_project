from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    email = models.EmailField(unique=True)
    is_verified = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']


# class Feedback(models.Model):
#     FEEDBACK_TYPES = [
#         ('water', 'Вода'),
#         ('electricity', 'Электричество'),
#         ('gas', 'Газ'),
#     ]

#     user = models.ForeignKey('User', on_delete=models.CASCADE, related_name='feedbacks')
#     title = models.CharField(max_length=255)
#     description = models.TextField()
#     type = models.CharField(max_length=20, choices=FEEDBACK_TYPES)
#     proposal = models.TextField(blank=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.title} ({self.type})"
