from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from rest_framework.status import HTTP_404_NOT_FOUND, HTTP_400_BAD_REQUEST
from django.db.models import Q
from accounts.models import Wallet
from .models import Transaction
from .services import TransactionService
from .serializers import TransactionSerializer
from decimal import Decimal


class TransactionHistoryView(APIView):
    permission_classes = [IsAuthenticated]
    pagination_class = PageNumberPagination

    def get(self, request):
        try:
            account = Wallet.objects.get(user=request.user)
        except Wallet.DoesNotExist:
            return Response(
                {"error": "Account not found."},
                status=HTTP_404_NOT_FOUND
            )
            
        # Get all transactions for this account (incoming or outgoing)
        transactions = Transaction.objects.filter(
            Q(from_account=account) | Q(to_account=account)
        ).order_by("-created_at")
        
        paginator = self.pagination_class()
        page = paginator.paginate_queryset(transactions, request)
        
        serializer = TransactionSerializer(page, many=True)
        return Response({
            "results": serializer.data,
            "count": transactions.count(),
        })


class TransferView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            amount = Decimal(request.data.get("amount", 0))
            # Accept both "to" and "recipient" parameter names
            target_username = request.data.get("to") or request.data.get("recipient")
            
            if not target_username:
                return Response(
                    {"error": "Recipient username required"},
                    status=HTTP_400_BAD_REQUEST
                )
                
            sender = Wallet.objects.get(user=request.user)
            receiver = Wallet.objects.get(user__username=target_username)
            TransactionService.transfer(sender, receiver, amount)
            return Response({"balance": float(sender.balance)})
        except Wallet.DoesNotExist:
            return Response(
                {"error": "Recipient not found or your account not found"},
                status=HTTP_404_NOT_FOUND
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=HTTP_400_BAD_REQUEST
            )


class NotificationsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response([])