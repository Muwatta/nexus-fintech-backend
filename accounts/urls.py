from django.urls import path
from .views import BalanceView, DepositView, WithdrawView, GetAccountView, ChangePasswordView

urlpatterns = [
    path("me/", GetAccountView.as_view(), name="get-account"),
    path("balance/", BalanceView.as_view(), name="balance"), 
    path("deposit/", DepositView.as_view(), name="deposit"),
    path("withdraw/", WithdrawView.as_view(), name="withdraw"),
    path("change-password/", ChangePasswordView.as_view(), name="change-password"),
]

