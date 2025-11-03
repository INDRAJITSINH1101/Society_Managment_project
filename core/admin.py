from django.contrib import admin
from .models import User,Society,BlockWing,Flat

# Register your models here.

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
  list_display = ('id','username','email','role','is_staff','is_superuser','mobile_number','address')
  list_filter = ('role','is_staff','is_superuser')
  search_fields = ('username','email','mobile_number')

@admin.register(Society)
class SocietyAdmin(admin.ModelAdmin):
  list_display = ('id','name','address')
  search_fields = ('name',)

@admin.register(BlockWing)
class BlockWingAdmin(admin.ModelAdmin):
  list_display = ('id','society','name')
  list_filter = ('society',)
  search_fields = ('name',)

@admin.register(Flat)
class FlatAdmin(admin.ModelAdmin):
  list_display = ('id','block_wing','flat_number','owner')
  list_filter = ('block_wing',)
  search_fields = ('flat_number',)
