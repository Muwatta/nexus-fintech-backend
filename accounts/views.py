from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.status import HTTP_201_CREATED, HTTP_400_BAD_REQUEST, HTTP_404_NOT_FOUND
from .models import Wallet
from .serializers import AccountSerializer, RegisterSerializer, UserSerializer
from rest_framework import generics, permissions
from rest_framework_simplejwt.views import TokenObtainPairView
from transactions.services import TransactionService
from decimal import Decimal
from django.contrib.auth import get_user_model

User = get_user_model()

class LoginView(TokenObtainPairView):
    permission_classes = [AllowAny]


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    
class ForgotPasswordView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get("email")
        print(f"Password reset requested for {email}")
        return Response({
            "detail": "If that email address is registered, you will receive instructions shortly."
        })


class GetAccountView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            wallet = request.user.wallet
        except Wallet.DoesNotExist:
            return Response(
                {"error": "Account not found. Please contact support or register."},
                status=HTTP_404_NOT_FOUND,
            )
        serializer = AccountSerializer(wallet)
        return Response(serializer.data)



class BalanceView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            wallet = request.user.wallet
            return Response({"balance": float(wallet.balance)})
        except Wallet.DoesNotExist:
            return Response(
                {"error": "Account not found. Please contact support or register."},
                status=HTTP_404_NOT_FOUND,
            )



class DepositView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            amount = Decimal(request.data.get("amount", 0))
            wallet = request.user.wallet
            TransactionService.deposit(wallet, amount)
            return Response({"balance": float(wallet.balance)})
        except Wallet.DoesNotExist:
            return Response({"error": "Account not found."}, status=HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=HTTP_400_BAD_REQUEST)


class WithdrawView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            amount = Decimal(request.data.get("amount", 0))
            wallet = request.user.wallet
            TransactionService.withdraw(wallet, amount)
            return Response({"balance": float(wallet.balance)})
        except Wallet.DoesNotExist:
            return Response({"error": "Account not found."}, status=HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=HTTP_400_BAD_REQUEST)


class WalletsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            wallet = request.user.wallet
            data = [
                {
                    "id": wallet.id,
                    "name": f"{request.user.username}'s Wallet",
                    "balance": float(wallet.balance),
                    "currency": "USD",
                    "created_at": wallet.created_at
                }
            ]
            return Response(data)
        except Wallet.DoesNotExist:
            return Response({"error": "Account not found."}, status=HTTP_404_NOT_FOUND)


class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        old_password = request.data.get("old_password")
        new_password = request.data.get("new_password")
        confirm_password = request.data.get("confirm_password")

        if not user.check_password(old_password):
            return Response({"error": "Current password incorrect."}, status=HTTP_400_BAD_REQUEST)

        if new_password != confirm_password:
            return Response({"error": "Passwords do not match."}, status=HTTP_400_BAD_REQUEST)

        if len(new_password or "") < 6:
            return Response({"error": "New password must be at least 6 characters."}, status=HTTP_400_BAD_REQUEST)

        user.set_password(new_password)
        user.save()
        return Response({"detail": "Password updated successfully."})

