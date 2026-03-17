from rest_framework import permissions

class HasResourcePermission(permissions.BasePermission):
    def __init__(self, resource_name, action):
        self.resource_name = resource_name
        self.action = action

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
            
        return request.user.roles.filter(
            role__permissions__resource__name=self.resource_name,
            role__permissions__action=self.action
        ).exists()

    def __call__(self):
        return self
