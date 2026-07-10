from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=12, unique=True, null=True)
    photo = models.ImageField(upload_to='users/', null=True)
    
    def __str__(self):
        return self.username