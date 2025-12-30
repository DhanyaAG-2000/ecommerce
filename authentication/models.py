from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission

class Rolechoice(models.TextChoices):

    ADMIN = 'ADMIN', 'ADMIN'

    CUSTOMERS = 'CUSTOMERS', 'CUSTOMERS'

class Profile(AbstractUser):

    role = models.CharField(max_length=30, choices=Rolechoice.choices)

   
    groups = models.ManyToManyField(
        Group,
        related_name='profile_set',  # prevents clash with auth.User.groups
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups'
    )

    user_permissions = models.ManyToManyField(
        Permission,
        related_name='profile_permissions_set',  # prevents clash with auth.User.user_permissions
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions'
    )

    def __str__(self):
        return f'{self.username} - {self.role}'

    class Meta:
        verbose_name = 'profile'
        verbose_name_plural = 'profile'
