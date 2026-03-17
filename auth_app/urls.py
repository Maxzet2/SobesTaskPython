from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    RegisterView, LogoutView, DeleteProfileView, UpdateProfileView, 
    AdminUserRolesView, ReportsView, OrdersView
)

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='refresh'),
    path('auth/logout/', LogoutView.as_view(), name='logout'),
    path('profile/update/', UpdateProfileView.as_view(), name='profile-update'),
    path('profile/delete/', DeleteProfileView.as_view(), name='profile-delete'),
    path('admin_api/roles/', AdminUserRolesView.as_view(), name='admin-roles'),
    path('business/reports/', ReportsView.as_view(), name='reports'),
    path('business/orders/', OrdersView.as_view(), name='orders'),
]
