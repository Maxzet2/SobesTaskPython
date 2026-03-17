from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework_simplejwt.tokens import RefreshToken
from .models import CustomUser, UserRole, Permission, Resource
from .serializers import RegistrationSerializer, UserProfileSerializer, UserRoleSerializer
from .permissions import HasResourcePermission

class RegisterView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegistrationSerializer

class LogoutView(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        try:
            refresh_token = request.data["refresh_token"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)

class DeleteProfileView(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        request.user.is_active = False
        request.user.save()
        try:
            refresh_token = request.data.get("refresh_token")
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()
        except Exception:
            pass
        return Response(status=status.HTTP_200_OK)

class UpdateProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = (IsAuthenticated,)

    def get_object(self):
        return self.request.user

class AdminUserRolesView(generics.ListCreateAPIView):
    queryset = UserRole.objects.all()
    serializer_class = UserRoleSerializer
    permission_classes = (IsAdminUser,)

class ReportsView(APIView):
    permission_classes = [IsAuthenticated, HasResourcePermission('reports', 'read')]

    def get(self, request):
        return Response([{"id": 1, "report": "Q1 Data"}, {"id": 2, "report": "Q2 Data"}])

class OrdersView(APIView):
    permission_classes = [IsAuthenticated, HasResourcePermission('orders', 'read')]

    def get(self, request):
        return Response([{"id": 101, "item": "Laptop"}, {"id": 102, "item": "Mouse"}])
