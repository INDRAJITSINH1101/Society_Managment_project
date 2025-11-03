from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import User,Society,BlockWing,Flat

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        token['role'] = user.role
        token['is_staff'] = user.is_staff

        return token

class SocirtySerializer(serializers.ModelSerializer):
  class Meta:
    model = Society
    fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
  class Meta:
    model = User
    fields = ('id', 'username', 'email', 'role')
    read_only_fields = ('role',)

class UserCreateSerializer(serializers.ModelSerializer):
  class Meta:
    model = User
    fields = ('username', 'email', 'password', 'role')
    extra_kwargs = {'password': {'write_only': True}}

  def create(self, validated_data):
    user = User.objects.create_user(**validated_data)
    return user
  
class BlockWingSerializer(serializers.ModelSerializer):
  society_name = serializers.ReadOnlyField(source='society.name')
  class Meta:
    model = BlockWing
    fields = ['id', 'society', 'society_name', 'name']
    read_only_field = ['society_name']

class FlatSerializer(serializers.ModelSerializer):
  block_wing_name = serializers.ReadOnlyField(source='block_wing.name')
  owner = serializers.SlugRelatedField(
    queryset=User.objects.all(), 
    slug_field='username',       
    required=False,              
    allow_null=True              
  )
  class Meta:
    model = Flat
    fields = ['id', 'block_wing', 'block_wing_name', 'flat_number', 'owner']
    read_only_fields = ['block_wing_name', 'owner_username']