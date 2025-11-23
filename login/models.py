from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
# Create your models here.

class Profile(models.Model):
    USER_ROLES=[
        ('particpant', _('مشارك')),
        ('organizer', _('منظم')),
        ('admin', _('مدير')),
    ]

    user= models.OneToOneField(User, on_delete=models.CASCADE)
    role= models.CharField(max_length=100, choices=USER_ROLES, default='normal')
    bio= models.TextField(blank=True)
    avatar= models.ImageField(upload_to='avatars/', blank=True, null=True)

    def is_organizer(self):
        return self.role == 'organizer'
    
    def is_admin(self):
        return self.role == 'admin'
    
