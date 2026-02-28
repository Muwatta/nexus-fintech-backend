from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView
from accounts.views import LoginView, WalletsView, RegisterView, ForgotPasswordView
from transactions.views import NotificationsView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/login/", LoginView.as_view(), name="token_obtain_pair"),
    path("api/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/auth/register/", RegisterView.as_view(), name="auth-register"),
    path("api/auth/forgot-password/", ForgotPasswordView.as_view(), name="auth-forgot-password"),
    path("api/accounts/", include("accounts.urls")),
    path("api/wallets/", WalletsView.as_view(), name="wallets"),
    path("api/notifications/", NotificationsView.as_view(), name="notifications"),
    path("api/transactions/", include("transactions.urls")),
]