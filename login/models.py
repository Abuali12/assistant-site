from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
# Create your models here.

class Profile(models.Model):
    user= models.OneToOneField(User, on_delete=models.CASCADE)
    is_organizer= models.BooleanField(default=False)
    is_teacher= models.BooleanField(default=False)
    bio= models.TextField(blank=True)
    avatar= models.ImageField(upload_to='avatars/', blank=True, null=True)

    def __str__(self):
        return f'{self.user}'
    
