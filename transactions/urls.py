from django.urls import path
from .views import TransferView, TransactionHistoryView

urlpatterns = [
    path("history/", TransactionHistoryView.as_view()),
    path("transfer/", TransferView.as_view()),
]