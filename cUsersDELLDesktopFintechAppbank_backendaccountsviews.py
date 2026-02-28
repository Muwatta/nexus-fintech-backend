class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            old_password = request.data.get("old_password")
            new_password = request.data.get("new_password")
            confirm_password = request.data.get("confirm_password")

            if not all([old_password, new_password, confirm_password]):
                return Response(
                    {"error": "All fields are required."},
                    status=HTTP_400_BAD_REQUEST,
                )

            if new_password != confirm_password:
                return Response(
                    {"error": "New passwords do not match."},
                    status=HTTP_400_BAD_REQUEST,
                )

            if len(new_password) < 6:
                return Response(
                    {"error": "Password must be at least 6 characters."},
                    status=HTTP_400_BAD_REQUEST,
                )

            # Verify old password
            if not request.user.check_password(old_password):
                return Response(
                    {"error": "Current password is incorrect."},
                    status=HTTP_400_BAD_REQUEST,
                )

            # Set new password
            request.user.set_password(new_password)
            request.user.save()

            return Response({"message": "Password changed successfully."})
        except Exception as e:
            return Response({"error": str(e)}, status=HTTP_400_BAD_REQUEST)
