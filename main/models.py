from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """
    Extends the default User model for customers.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='userprofile')
    phone = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.user.username


class DriverProfile(models.Model):
    """
    Extends the default User model for drivers.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='driverprofile')
    phone = models.CharField(max_length=15)
    address = models.TextField()
    license_number = models.CharField(max_length=50, unique=True)
    vehicle_type = models.CharField(max_length=20)
    license_document = models.ImageField(upload_to='driver_docs/')
    aadhar_document = models.ImageField(upload_to='driver_docs/')

    def __str__(self):
        return self.user.username
