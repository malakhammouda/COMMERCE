from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    BUYER = 'buyer'
    SELLER = 'seller'
    ADMIN = 'admin'

    ROLE_CHOICES = [
        (BUYER, 'Buyer'),
        (SELLER, 'Seller'),
        (ADMIN, 'Admin'),
    ]

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default=BUYER
    )
    def __str__(self):
        return f"{self.username} ({self.role})"