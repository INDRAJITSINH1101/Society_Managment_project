from django.db import models
from django.contrib.auth.models import AbstractUser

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

class User(AbstractUser):
  role = models.PositiveSmallIntegerField(choices=ROLE_CHOICES, default=MEMBER)

  class Mets:
    verbos_name = "System User"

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
