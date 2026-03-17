import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from auth_app.models import CustomUser, Role, Resource, Permission, UserRole

def populate():
    admin_user, _ = CustomUser.objects.get_or_create(
        email="admin@test.com", 
        defaults={"first_name": "Admin", "last_name": "User", "is_staff": True, "is_superuser": True}
    )
    if not admin_user.check_password("admin123"):
        admin_user.set_password("admin123")
        admin_user.save()

    client, _ = CustomUser.objects.get_or_create(
        email="user@test.com", 
        defaults={"first_name": "Test", "last_name": "User"}
    )
    if not client.check_password("user123"):
        client.set_password("user123")
        client.save()

    reports_res, _ = Resource.objects.get_or_create(name="reports")
    orders_res, _ = Resource.objects.get_or_create(name="orders")

    admin_role, _ = Role.objects.get_or_create(name="AdminRole")
    client_role, _ = Role.objects.get_or_create(name="ClientRole")

    Permission.objects.get_or_create(role=admin_role, resource=reports_res, action="read")
    Permission.objects.get_or_create(role=admin_role, resource=orders_res, action="read")

    Permission.objects.get_or_create(role=client_role, resource=reports_res, action="read")

    UserRole.objects.get_or_create(user=admin_user, role=admin_role)
    UserRole.objects.get_or_create(user=client, role=client_role)
    
    print("Test data populated successfully!")

if __name__ == '__main__':
    populate()
