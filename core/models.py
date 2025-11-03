from django.db import models
from django.contrib.auth.models import AbstractUser,Group,Permission
from django.contrib.auth.base_user import BaseUserManager

# Create your models here.
ADMIN = 1
SUBADMIN = 2
MEMBER = 3
STAFF = 4

ROLE_CHOICES = (
    (ADMIN, 'Admin'),
    (SUBADMIN, 'Subadmin'),
    (MEMBER, 'Society Member'),
    (STAFF, 'Staff'),
)

class CustomUserManager(BaseUserManager):
    def create_user(self, username, email, password, **extra_fields):
      if not email:
          raise ValueError(('The Email must be set'))
      extra_fields.setdefault('is_approved', False)
      email = self.normalize_email(email)
      user = self.model(username=username, email=email, **extra_fields)
      user.set_password(password)
      user.save()
      return user

    def create_superuser(self, username, email, password, **extra_fields):
      extra_fields.setdefault('is_staff', True)
      extra_fields.setdefault('is_superuser', True)
      extra_fields.setdefault('is_active', True)
      extra_fields.setdefault('role', ADMIN) 
      extra_fields.setdefault('is_approved', True)

      if extra_fields.get('is_staff') is not True:
          raise ValueError(('Superuser must have is_staff=True.'))
      if extra_fields.get('is_superuser') is not True:
          raise ValueError(('Superuser must have is_superuser=True.'))
      if extra_fields.get('role') != ADMIN:
          raise ValueError(('Superuser must have role=ADMIN.'))
          
      return self.create_user(username, email, password, **extra_fields)

class User(AbstractUser):
  role = models.PositiveSmallIntegerField(choices=ROLE_CHOICES, default=MEMBER)
  is_approved = models.BooleanField(default=False)
  groups = models.ManyToManyField(Group, related_name='core_user_set', blank=True)
  user_permissions = models.ManyToManyField(Permission, related_name='core_user_perm_set', blank=True)
  mobile_number = models.CharField(max_length=15, unique=True, null=True, blank=True)
  address = models.TextField(null=True, blank=True)
  permanent_address = models.TextField(null=True, blank=True)

  objects = CustomUserManager()

  class Meta:
    verbose_name = "System User"

class Society(models.Model):
  name = models.CharField(max_length=100, unique=False)
  address = models.TextField()

  def __str__(self):
    return self.name
  
class BlockWing(models.Model):
    society = models.ForeignKey(Society, on_delete=models.CASCADE, related_name='blocks_wings')
    name = models.CharField(max_length=50) # e.g., 'A Wing', 'Block 1'

    class Meta:
      unique_together = ('society', 'name')
      verbose_name = "Block/Wing"

    def __str__(self):
      return f"{self.society.name} - {self.name}"
    
class Flat(models.Model):
    block_wing = models.ForeignKey(BlockWing, on_delete=models.CASCADE, related_name='flats')
    flat_number = models.CharField(max_length=20)
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='owned_flats')

    class Meta:
      unique_together = ('block_wing', 'flat_number')

    def __str__(self):
      return f"{self.flat_number} ({self.block_wing.name})"
