from rest_framework.permissions import BasePermission
from .models import ADMIN,SUBADMIN,MEMBER,STAFF

class IsAdmin(BasePermission):
  def has_permission(self, request, view):
    return bool(request.user and request.user.is_authanticated and request.user.role == ADMIN)
  
class IsSubadmin(BasePermission):
  def has_permission(self, request, view):
    return bool(request.user and request.user.is_authanticated and request.user.role == SUBADMIN)
  
class IsAdminOrSubadmin(BasePermission):
  def has_permission(self, request, view):
    return bool(request.user and request.user.is_authanticated and request.user.role in [ADMIN, SUBADMIN])
  
class IsMember(BasePermission):
  def has_permission(self, request, view):
    return bool(request.user and request.user.is_authenticated and request.user.role == MEMBER)