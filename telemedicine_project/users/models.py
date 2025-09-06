from django.db import models
from django.contrib.auth.models import AbstractUser

class NewUser(AbstractUser):
    ROLES = (
        ('patient', 'Patient'),
        ('doctor', 'Doctor'),
    )
    role = models.CharField(max_length=10, choices=ROLES)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.username
