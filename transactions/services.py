from decimal import Decimal
from django.db import transaction
from .models import Transaction
from accounts.models import Wallet

class TransactionService:
    @staticmethod
    @transaction.atomic
    def deposit(account: Wallet, amount: Decimal):
        account.deposit(amount)
        Transaction.objects.create(to_account=account, amount=amount, type="deposit")

    @staticmethod
    @transaction.atomic
    def withdraw(account: Wallet, amount: Decimal):
        account.withdraw(amount)
        Transaction.objects.create(from_account=account, amount=amount, type="withdraw")

    @staticmethod
    @transaction.atomic
    def transfer(sender: Wallet, receiver: Wallet, amount: Decimal):
        sender.withdraw(amount)
        receiver.deposit(amount)
        Transaction.objects.create(from_account=sender, to_account=receiver, amount=amount, type="transfer")