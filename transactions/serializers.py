from rest_framework import serializers
from .models import Transaction
from accounts.models import Wallet, User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username")


class WalletSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Wallet
        fields = ("id", "user", "balance")


class TransactionSerializer(serializers.ModelSerializer):
    status = serializers.SerializerMethodField()

    class Meta:
        model = Transaction
        fields = ("id", "type", "amount", "created_at", "status")

    def get_status(self, obj):
        # All transactions are successful for now
        return "success"
