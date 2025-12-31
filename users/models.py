from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CUSTOMER = "customer"
    ROLE_COOK = "cook"
    ROLE_DRIVER = "driver"
    ROLE_ADMIN = "admin"
    ROLE_CHOICES = [
        (ROLE_CUSTOMER, "Customer"),
        (ROLE_COOK, "Cook"),
        (ROLE_DRIVER, "Driver"),
        (ROLE_ADMIN, "Admin"),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_CUSTOMER)
    phone = models.CharField(max_length=30, blank=True)
    dui = models.CharField(max_length=10, blank=True)
    birthday= models.CharField(max_length=10, blank=True)
    gender = models.CharField(max_length=6, blank=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    email = models.EmailField(unique=True)
    def __str__(self):
        return self.username