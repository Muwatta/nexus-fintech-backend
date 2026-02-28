from rest_framework import serializers
from .models import User, Wallet
from django.contrib.auth import get_user_model

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username", "email", "password")
        extra_kwargs = {
            "password": {"write_only": True},
            "id": {"read_only": True},
            "email": {"required": False, "allow_blank": True},
        }

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        Wallet.objects.create(user=user)
        return user


class AccountSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)
    kyc_verified = serializers.BooleanField(source='user.is_verified', read_only=True)
    
    class Meta:
        model = Wallet
        fields = ("id", "username", "email", "balance", "kyc_verified")


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "is_verified"]
        read_only_fields = ["id", "is_verified"]