from django.db import models
from django.contrib.auth.models import User  # default User for authentication

# Driver Model
class Driver(models.Model):
    fname = models.CharField(max_length=50)
    lname = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    pincode = models.CharField(max_length=10)
    age = models.IntegerField()
    license = models.ImageField(upload_to='driver_docs/')
    aadhar = models.ImageField(upload_to='driver_docs/')
    expiry = models.DateField()
    vehicle_type = models.CharField(max_length=20)
    photo = models.ImageField(upload_to='driver_docs/')

    def _str_(self):
        return f"{self.fname} {self.lname}"


