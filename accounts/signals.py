from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User, Wallet


@receiver(post_save, sender=User)
def create_bank_account(sender, instance, created, **kwargs):
    """Create a Wallet whenever a new User is created"""
    if created:
        Wallet.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_bank_account(sender, instance, **kwargs):
    """Ensure the Wallet is saved when the User is saved"""
    if hasattr(instance, 'account'):
        instance.account.save()
