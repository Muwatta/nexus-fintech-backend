from django.db import models
from accounts.models import Wallet
from decimal import Decimal
from django.db import transaction as db_transaction

class Transaction(models.Model):
    TYPE_CHOICES = [
        ("deposit", "Deposit"),
        ("withdraw", "Withdraw"),
        ("transfer", "Transfer"),
    ]

    from_account = models.ForeignKey(
        Wallet, on_delete=models.CASCADE, null=True, blank=True, related_name="outgoing_transactions"
    )
    to_account = models.ForeignKey(
        Wallet, on_delete=models.CASCADE, null=True, blank=True, related_name="incoming_transactions"
    )
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]