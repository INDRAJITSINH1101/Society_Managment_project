from rest_framework.permissions import BasePermission
from .models import ADMIN,SUBADMIN,MEMBER,STAFF

class IsAdmin(BasePermission):
  def has_permission(self, request, view):
    print("DEBUG:", request.user, request.user.is_authenticated, getattr(request.user, 'role', None))
    return bool(request.user and request.user.is_authenticated and request.user.role == ADMIN)
  
class IsSubadmin(BasePermission):
  def has_permission(self, request, view):
    return bool(request.user and request.user.is_authenticated and request.user.role == SUBADMIN)
  
class IsAdminOrSubadmin(BasePermission):
  def has_permission(self, request, view):
    return bool(request.user and request.user.is_authenticated and request.user.role in [ADMIN, SUBADMIN])
  
class IsMember(BasePermission):
  def has_permission(self, request, view):
    return bool(request.user and request.user.is_authenticated and request.user.role == MEMBER)
  
class IsAdminOrOwner(BasePermission):
  def has_object_permission(self, request, view, obj):
    if request.user and request.user.is_authenticated and request.user.role == ADMIN:
      return True
    return obj == request.user