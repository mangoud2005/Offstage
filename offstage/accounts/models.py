from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    """
    Custom User model for the OffStage system.
    Additional fields will be added as the project grows.
    """
    phone=models.CharField(max_length=20, blank=True)
    profile_image = models.ImageField(upload_to="employees/profile/",blank=True,null=True )
    hire_date = models.DateField(blank=True,null=True)
    def __str__(self):
        return self.get_full_name() or self.username


# Create your models here.
