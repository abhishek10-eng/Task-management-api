from django.db import models
from django.contrib.auth.models import AbstractBaseUser

class RoleChoices(models.TextChoices):

    admin = 'admin','admin'
    user = 'user','user'

class Profile(AbstractBaseUser):

    role = models.CharField(max_length=100,choices=RoleChoices.choices)

    def __str__(self):
        return self.name

    class Meta:

        verbose_name_plural = 'profile'
