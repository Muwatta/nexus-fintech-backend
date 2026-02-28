from django.contrib import admin
from django.contrib.auth import get_user_model
from .models import Wallet

User = get_user_model()

@admin.register(User)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = (
        "username",
        "email",
        "is_staff",
        "is_superuser",
        "is_verified",
    )
    search_fields = ("username", "email")
    list_filter = ("is_staff", "is_superuser", "is_verified")

@admin.register(Wallet)
class WalletAdmin(admin.ModelAdmin):
    list_display = ("user", "balance", "created_at", "updated_at")
    search_fields = ("user__username",)
    list_filter = ("created_at",)
