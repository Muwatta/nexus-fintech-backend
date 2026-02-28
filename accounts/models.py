from django.contrib.auth.models import AbstractUser
from django.db import models
from decimal import Decimal

class User(AbstractUser):
    is_verified = models.BooleanField(default=False)

class Wallet(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="wallet")
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def deposit(self, amount: Decimal):
        self.balance += amount
        self.save(update_fields=["balance", "updated_at"])

    def withdraw(self, amount: Decimal):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        self.save(update_fields=["balance", "updated_at"])

    def __str__(self):
        return f"{self.user.username} - {self.balance}"