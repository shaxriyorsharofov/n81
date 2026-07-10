from rest_framework.permissions import BasePermission, SAFE_METHODS #['GET', "OPTIONS", "HEAD"]


class IsOwnerOrAdmin(BasePermission):    
    def has_object_permission(self, request, view, obj):     
        return request.user.is_staff or request.user == obj.user
    

class IsAdminPer(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_staff
    
    